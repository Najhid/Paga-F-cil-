from decimal import Decimal

import pytest

from src.approval import decide_loan
from src.config import DECLARED_MONTHLY_INCOME

INCOME = DECLARED_MONTHLY_INCOME
LIMIT = Decimal("6500.00")
SHARE = Decimal("0.30")


def decide(
    cart: str,
    payments: str,
    income: Decimal = INCOME,
    outstanding: str = "0",
    existing: dict[str, Decimal] | None = None,
):
    proposed_payments = {"2026-12": Decimal(payments)}
    return decide_loan(
        Decimal(cart),
        proposed_payments,
        income,
        LIMIT,
        SHARE,
        Decimal(outstanding),
        existing,
    )


def test_approves_when_amount_and_payment_fit() -> None:
    decision = decide("2200.00", "531.67")

    assert decision.approved
    assert decision.reasons == ()


def test_amount_exactly_at_the_credit_limit_is_approved() -> None:
    assert decide("6500.00", "1343.33").approved


def test_amount_above_the_credit_limit_is_rejected() -> None:
    decision = decide("6500.01", "1343.34")

    assert not decision.approved
    assert len(decision.reasons) == 1
    assert "credit limit" in decision.reasons[0]


def test_credit_limit_includes_outstanding_principal() -> None:
    decision = decide("3000.00", "500.00", outstanding="4000.00")

    assert not decision.approved
    assert "outstanding principal" in decision.reasons[0]
    assert "available: $2,500.00 MXN" in decision.reasons[0]


def test_payment_exactly_at_the_income_share_is_approved() -> None:
    assert decide("5000.00", "1800.00").approved


def test_payment_above_the_income_share_is_rejected() -> None:
    decision = decide("5000.00", "1800.01")

    assert not decision.approved
    assert "Combined installments" in decision.reasons[0]
    assert "30% of declared income" in decision.reasons[0]


def test_existing_installments_are_aggregated_by_month() -> None:
    decision = decide(
        "1000.00",
        "500.00",
        existing={"2026-12": Decimal("1300.01")},
    )

    assert not decision.approved
    assert "Combined installments in 2026-12 would be $1,800.01 MXN" in decision.reasons[0]


@pytest.mark.parametrize(
    ("income", "approved"),
    [("1772.24", True), ("1772.23", False)],
)
def test_spec_minimum_income_for_the_six_month_example(income: str, approved: bool) -> None:
    assert decide("2200.00", "531.67", Decimal(income)).approved is approved


def test_both_reasons_are_reported_when_both_checks_fail() -> None:
    decision = decide("8000.00", "4000.00", outstanding="1.00")

    assert not decision.approved
    assert len(decision.reasons) == 2
