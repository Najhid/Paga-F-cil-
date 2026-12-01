from dataclasses import dataclass
from decimal import Decimal
from typing import Mapping

from src.config import (
    CREDIT_LIMIT,
    DECLARED_MONTHLY_INCOME,
    MAX_INSTALLMENT_SHARE_OF_INCOME,
)


@dataclass(frozen=True)
class ApprovalDecision:
    approved: bool
    reasons: tuple[str, ...]


def decide_loan(
    cart_total: Decimal,
    proposed_monthly_payments: Mapping[str, Decimal],
    declared_monthly_income: Decimal = DECLARED_MONTHLY_INCOME,
    credit_limit: Decimal = CREDIT_LIMIT,
    max_share_of_income: Decimal = MAX_INSTALLMENT_SHARE_OF_INCOME,
    outstanding_principal: Decimal = Decimal("0"),
    existing_monthly_payments: Mapping[str, Decimal] | None = None,
) -> ApprovalDecision:
    """Approve only when total principal exposure and every monthly payment fit.

    What it computes: (1) existing unpaid principal plus the new cart must not exceed
    the credit limit, and (2) existing plus proposed installments in any calendar month
    must not exceed the allowed share of declared monthly income.

    Why these checks: the limit constrains cumulative principal exposure rather than
    each purchase in isolation; aggregating scheduled payments prevents multiple loans
    from bypassing the monthly affordability cap. Both thresholds are product assumptions,
    not regulatory limits.
    """
    reasons: list[str] = []
    total_principal = outstanding_principal + cart_total
    if total_principal > credit_limit:
        available_credit = max(Decimal("0"), credit_limit - outstanding_principal)
        reasons.append(
            "Requested amount plus outstanding principal is above the credit limit "
            f"of ${credit_limit:,.2f} MXN (available: ${available_credit:,.2f} MXN)."
        )

    max_monthly_payment = declared_monthly_income * max_share_of_income
    combined_payments = dict(existing_monthly_payments or {})
    for month, amount in proposed_monthly_payments.items():
        combined_payments[month] = combined_payments.get(month, Decimal("0")) + amount
    highest_month, highest_payment = max(
        combined_payments.items(),
        key=lambda item: item[1],
        default=("", Decimal("0")),
    )
    if highest_payment > max_monthly_payment:
        reasons.append(
            f"Combined installments in {highest_month} would be "
            f"${highest_payment:,.2f} MXN, above {max_share_of_income:.0%} of "
            f"declared income (${max_monthly_payment:,.2f} MXN)."
        )
    return ApprovalDecision(approved=not reasons, reasons=tuple(reasons))
