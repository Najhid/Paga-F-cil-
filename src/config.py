from decimal import Decimal

# These are planning assumptions from the financial model, not contracted terms.
ANNUAL_NOMINAL_INTEREST_RATE = Decimal("0.90")
MONTHLY_INTEREST_RATE = ANNUAL_NOMINAL_INTEREST_RATE / Decimal("12")
MERCHANT_FEE_RATE = Decimal("0.06")

# Terms offered at checkout, in months (SPEC.md core flow).
TERMS_MONTHS = (3, 6, 9, 12)

# Sample cart for the demo, in MXN. The MXN 2,200 budget average is informed by a small
# student questionnaire and is not a verified bookstore sales average.
EXAMPLE_CART_TOTAL = Decimal("2200.00")

# León's declared monthly income in MXN. Invented for the demo (SPEC.md data model).
DECLARED_MONTHLY_INCOME = Decimal("6000.00")

# Initial credit limit in MXN: the largest cart total we approve (SPEC.md approval rule).
CREDIT_LIMIT = Decimal("6500.00")

# Largest share of declared monthly income that one monthly installment may take.
# The credit limit and this share are product-design assumptions, not regulatory limits.
MAX_INSTALLMENT_SHARE_OF_INCOME = Decimal("0.30")
