import sqlite3
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from src.pricing import CENT, calculate_quote

# An installment becomes defaulted only after it is more than 45 days past due.
DEFAULT_AFTER_DAYS = 45


def create_loan(
    connection: sqlite3.Connection,
    user_id: int,
    merchant_id: int,
    cart_total: Decimal,
    term_months: int,
    created_on: date,
) -> int:
    """Record an approved loan, simulated merchant payout and installment schedule.

    The merchant fee is price times the merchant fee rate, and the simulated payout is
    price minus that fee. This is the SPEC's payout model; no money actually moves.
    """
    merchant = connection.execute(
        "SELECT fee_rate FROM merchants WHERE id = ?", (merchant_id,)
    ).fetchone()
    if merchant is None:
        raise LookupError("Merchant not found.")

    quote = calculate_quote(cart_total, term_months, created_on)
    fee_rate = Decimal(merchant["fee_rate"])
    merchant_fee = (cart_total * fee_rate).quantize(CENT, rounding=ROUND_HALF_UP)
    funded_amount = cart_total - merchant_fee

    cursor = connection.execute(
        "INSERT INTO loans (user_id, merchant_id, price, term_months, merchant_fee, "
        "funded_amount, total_interest, total_to_repay, status, created_on) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'active', ?)",
        (
            user_id,
            merchant_id,
            str(cart_total),
            term_months,
            str(merchant_fee),
            str(funded_amount),
            str(quote.interest),
            str(quote.total_repayment),
            created_on.isoformat(),
        ),
    )
    loan_id = int(cursor.lastrowid)
    connection.executemany(
        "INSERT INTO installments (loan_id, number, due_date, amount, status) "
        "VALUES (?, ?, ?, ?, 'pending')",
        [
            (loan_id, item.number, item.due_date.isoformat(), str(item.amount))
            for item in quote.installments
        ],
    )
    connection.commit()
    return loan_id


def refresh_statuses(connection: sqlite3.Connection, loan_id: int, today: date) -> None:
    """Apply the late and default rules from SPEC.md and update the loan status."""
    rows = connection.execute(
        "SELECT number, due_date, status FROM installments WHERE loan_id = ?", (loan_id,)
    ).fetchall()
    for row in rows:
        days_past_due = (today - date.fromisoformat(row["due_date"])).days
        status = row["status"]
        new_status = status
        if status in ("pending", "late"):
            if days_past_due > DEFAULT_AFTER_DAYS:
                new_status = "defaulted"
            elif status == "pending" and days_past_due > 0:
                new_status = "late"
        if new_status != status:
            connection.execute(
                "UPDATE installments SET status = ? WHERE loan_id = ? AND number = ?",
                (new_status, loan_id, row["number"]),
            )

    statuses = [
        row["status"]
        for row in connection.execute(
            "SELECT status FROM installments WHERE loan_id = ?", (loan_id,)
        )
    ]
    if "defaulted" in statuses:
        loan_status = "defaulted"
    elif all(status == "paid" for status in statuses):
        loan_status = "paid"
    else:
        loan_status = "active"
    connection.execute("UPDATE loans SET status = ? WHERE id = ?", (loan_status, loan_id))
    connection.commit()


def mark_installment(
    connection: sqlite3.Connection, loan_id: int, number: int, today: date
) -> None:
    """Mark one installment as paid after applying automatic late/default transitions."""
    refresh_statuses(connection, loan_id, today)
    row = connection.execute(
        "SELECT status FROM installments WHERE loan_id = ? AND number = ?",
        (loan_id, number),
    ).fetchone()
    if row is None:
        raise LookupError("Installment not found.")
    status = row["status"]
    if status in ("paid", "defaulted"):
        raise ValueError(f"A {status} installment cannot be changed.")
    connection.execute(
        "UPDATE installments SET status = 'paid', paid_date = ? "
        "WHERE loan_id = ? AND number = ?",
        (today.isoformat(), loan_id, number),
    )
    connection.commit()
    refresh_statuses(connection, loan_id, today)


def get_loan_for_user(
    connection: sqlite3.Connection, loan_id: int, user_id: int
) -> sqlite3.Row | None:
    """Return a loan only if it belongs to the signed-in user."""
    return connection.execute(
        "SELECT * FROM loans WHERE id = ? AND user_id = ?", (loan_id, user_id)
    ).fetchone()


def list_installments(connection: sqlite3.Connection, loan_id: int) -> list[sqlite3.Row]:
    return connection.execute(
        "SELECT * FROM installments WHERE loan_id = ? ORDER BY number", (loan_id,)
    ).fetchall()


def balance(connection: sqlite3.Connection, loan_id: int) -> Decimal:
    """Sum unpaid installments to calculate the remaining amount owed."""
    return sum(
        (
            Decimal(row["amount"])
            for row in list_installments(connection, loan_id)
            if row["status"] != "paid"
        ),
        Decimal("0"),
    )


def outstanding_principal(connection: sqlite3.Connection, user_id: int) -> Decimal:
    """Sum principal not yet repaid across a user's loans.

    What it computes: original principal less the equal-principal portions attached
    to installments already marked paid.

    Why this formula: the credit limit is a principal exposure cap; scheduled interest
    belongs in the separate monthly-payment affordability check.
    """
    rows = connection.execute(
        "SELECT l.id, l.price, l.term_months, i.number, i.status "
        "FROM loans AS l JOIN installments AS i ON i.loan_id = l.id "
        "WHERE l.user_id = ? ORDER BY l.id, i.number",
        (user_id,),
    ).fetchall()
    principal_by_loan: dict[int, Decimal] = {}
    paid_principal_by_loan: dict[int, Decimal] = {}
    for row in rows:
        loan_id = row["id"]
        principal = Decimal(row["price"])
        term_months = row["term_months"]
        principal_by_loan[loan_id] = principal
        if row["status"] == "paid":
            regular_principal = (principal / term_months).quantize(
                CENT, rounding=ROUND_HALF_UP
            )
            paid_principal = (
                principal - regular_principal * (term_months - 1)
                if row["number"] == term_months
                else regular_principal
            )
            paid_principal_by_loan[loan_id] = (
                paid_principal_by_loan.get(loan_id, Decimal("0")) + paid_principal
            )
    return sum(
        (
            principal_by_loan[loan_id] - paid_principal_by_loan.get(loan_id, Decimal("0"))
            for loan_id in principal_by_loan
        ),
        Decimal("0"),
    )


def monthly_installment_obligations(
    connection: sqlite3.Connection, user_id: int, today: date
) -> dict[str, Decimal]:
    """Aggregate unpaid scheduled payments by due month, rolling arrears into this month."""
    rows = connection.execute(
        "SELECT i.due_date, i.amount FROM loans AS l "
        "JOIN installments AS i ON i.loan_id = l.id "
        "WHERE l.user_id = ? AND i.status != 'paid'",
        (user_id,),
    ).fetchall()
    obligations: dict[str, Decimal] = {}
    for row in rows:
        due_date = date.fromisoformat(row["due_date"])
        month = today.strftime("%Y-%m") if due_date < today else due_date.strftime("%Y-%m")
        obligations[month] = obligations.get(month, Decimal("0")) + Decimal(row["amount"])
    return obligations
