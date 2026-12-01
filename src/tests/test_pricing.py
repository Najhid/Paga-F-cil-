from datetime import date
from decimal import Decimal

import pytest

from src.pricing import add_months, calculate_quote, effective_annual_rate


@pytest.mark.parametrize(
    ("term_months", "interest", "total_repayment", "monthly_payment"),
    [
        (3, "330.00", "2530.00", "898.33"),
        (6, "577.50", "2777.50", "531.67"),
        (9, "825.02", "3025.02", "409.44"),
        (12, "1072.50", "3272.50", "348.33"),
    ],
)
def test_calculate_quote_for_example_cart(
    term_months: int,
    interest: str,
    total_repayment: str,
    monthly_payment: str,
) -> None:
    quote = calculate_quote(Decimal("2200.00"), term_months, date(2026, 1, 15))

    assert quote.interest == Decimal(interest)
    assert quote.total_repayment == Decimal(total_repayment)
    assert quote.monthly_payment == Decimal(monthly_payment)
    assert sum(
        (installment.amount for installment in quote.installments), Decimal("0")
    ) == quote.total_repayment
    assert len(quote.installments) == term_months
    assert all(
        earlier.amount > later.amount
        for earlier, later in zip(quote.installments, quote.installments[1:])
    )


@pytest.mark.parametrize(
    ("checkout_date", "months", "expected_due_date"),
    [
        (date(2026, 1, 31), 1, date(2026, 2, 28)),
        (date(2024, 1, 31), 1, date(2024, 2, 29)),
        (date(2026, 1, 31), 2, date(2026, 3, 31)),
    ],
)
def test_add_months_clamps_to_last_day_when_needed(
    checkout_date: date, months: int, expected_due_date: date
) -> None:
    assert add_months(checkout_date, months) == expected_due_date


@pytest.mark.parametrize("cart_total", [Decimal("0"), Decimal("-1"), Decimal("NaN")])
def test_calculate_quote_rejects_invalid_cart_total(cart_total: Decimal) -> None:
    with pytest.raises(ValueError, match="finite amount greater than zero"):
        calculate_quote(cart_total, 3, date(2026, 1, 15))


@pytest.mark.parametrize("term_months", [0, 1, 4, 24])
def test_calculate_quote_rejects_unsupported_term(term_months: int) -> None:
    with pytest.raises(ValueError, match="Term must be one of"):
        calculate_quote(Decimal("2200.00"), term_months, date(2026, 1, 15))


@pytest.mark.parametrize(
    ("term_months", "expected_rate"),
    [(3, 138.18), (6, 138.18), (9, 138.18), (12, 138.18)],
)
def test_effective_annual_rate_for_example_cart(
    term_months: int, expected_rate: float
) -> None:
    quote = calculate_quote(Decimal("2200.00"), term_months, date(2026, 1, 15))

    assert float(quote.effective_annual_rate) == pytest.approx(expected_rate, abs=0.1)


def test_effective_annual_rate_known_case() -> None:
    # Paying 110 one month after receiving 100 is 10% per month, so 1.1^12 - 1 = 213.84%.
    rate = effective_annual_rate(Decimal("100"), (Decimal("110"),))

    assert float(rate) == pytest.approx(213.84, abs=0.01)


def test_effective_annual_rate_is_zero_without_interest() -> None:
    rate = effective_annual_rate(Decimal("100"), (Decimal("50"), Decimal("50")))

    assert rate == Decimal("0.00")
