# PagaFácil

A university-focused Buy Now, Pay Later (BNPL) prototype for Mexico. The app simulates
checkout, a merchant payout record and installment tracking; it does not move money or
perform real credit checks.

Course: FIN506 Financial Technology · Universidad Panamericana · Fall 2026

> **Academic prototype and budget case only.** Users, merchants and transactions in the
> demo are invented. The financial model is a prospective scenario, not historical
> performance, a bank commitment, or an approved fundraising plan.

## Current financial case

The accompanying `PagaFacil_Financial_Model.xlsx` is the current V8 model.

- Average ticket: **MXN 2,200**, a rounded budget estimate informed by a small student
  questionnaire; it is not a verified bookstore sales average.
- Core modeled term: **6 months**. The app also shows 3-, 9- and 12-month scenarios.
- Customer pricing: **90% nominal annual**, equivalent to **7.5% monthly** on the opening
  balance, with equal principal installments. Monthly payments therefore decline.
- Merchant fee: **6%** of ticket.
- Six-month example: MXN 2,200 ticket, MXN 577.50 interest, MXN 2,777.50 total repayment,
  first payment MXN 531.67, merchant fee MXN 132 and simulated merchant payout MXN 2,068.
- Modeled gross contribution: **MXN 360.84 per loan**, after the modeled bank funding cost,
  expected credit loss, credit-bureau cost and zero collection-cost assumption; before
  customer acquisition, onboarding and fixed operating costs.
- Bank-partner concept: PagaFácil plans to work with a bank; no partner is selected or
  contracted. The budget scenario assumes **80% bank funding at TIIE + 6 percentage
  points** and 20% PagaFácil equity for the loan book, while modeling PagaFácil as retaining
  the receivable, collecting payments and bearing modeled credit losses. These are
  unverified scenario allocations, not agreed partner roles.
- Credit loss of **11.31% of ticket**, 2 financed purchases per active customer per year,
  4-year average customer horizon and 100% approved-to-first-purchase activation are
  planning assumptions. Activation is an optimistic case, not measured conversion.
- Paid social scenario: MXN 30,000 in Year 1, growing 10% annually; USD 0.259 cost per
  click, MXN 19.7268/USD reference FX, 8.2% click-to-registration, 80% registration-to-
  approval and 100% approval-to-first-purchase. The first-year funnel implies about 385
  new transacting customers, not a measured campaign result. The 8.2% click-to-registration
  figure is a provisional external reference whose source definition does not match the
  model's click-to-registration denominator; the 80% approval and 100% activation rates are
  team assumptions. None is observed PagaFácil conversion data. The USD 0.259 CPC is a
  broad finance/fintech category benchmark, not Mexico-specific.

Model outputs (MXN thousands, rounded):

| Fiscal year | Active customers | Revenue | Gross profit | Operating expenses | Model EBITDA* |
|---|---:|---:|---:|---:|---:|
| 1 | 385 | 514.8 | 249.7 | 609.6 | (359.9) |
| 2 | 809 | 1,112.9 | 552.7 | 554.3 | (1.6) |
| 3 | 1,275 | 1,770.7 | 885.9 | 867.9 | 18.0 |
| 4 | 1,788 | 2,494.4 | 1,252.5 | 925.7 | 326.8 |
| 5 | 1,966 | 2,775.6 | 1,406.0 | 983.9 | 422.0 |

The break-even calculation includes fixed costs, acquisition and onboarding: modeled
annual break-even volume is 1,922, 1,623, 2,494, 2,557 and 2,617 loans in Years 1–5.
Annual cash flow reaches a maximum cumulative funding need of about MXN 424,719 at the
end of Year 3. The Valuation sheet applies a 20% buffer and rounds this to a MXN 550,000
modeled funding requirement. This is not an investor offer or a validated cash runway.

*The workbook labels this “Model EBITDA (includes bank funding cost).” It is not
conventional EBITDA before financing costs. Interest and bank costs are accrued by
installment month; expected credit loss is expensed in the P&L, while cash losses are
distributed across installments. Annual cash flow does not measure peak intra-year
liquidity.

The selected company financing instrument is **priced equity**. This records the intended
instrument, not a financing offer: no pre-money valuation, share price, share class, amount
to raise or investor ownership percentage has been agreed. This is separate from the
20% PagaFácil equity share in the loan-book funding scenario.

Valuation methods are illustrative: the current P/B and P/E methods return negative
pre-money values, while the simplified DCF is positive. Their average does not establish a
defensible fair value or issue price. The funding requirement and company valuation are
different questions; the model does not yet support an issue price or finalized equity
terms.

Hosted test environment: [https://najhid21.pythonanywhere.com](https://najhid21.pythonanywhere.com).
The free PythonAnywhere site must be renewed by signing in monthly and selecting
**Run until 1 month from today** on the Web tab.

## Evidence and limits

- The ticket estimate draws on 25 student questionnaires: 13 Finance and 12 Law students
  in 3rd–5th semester. This convenience sample is not representative of the full
  Universidad Panamericana population. The workbook notes approximate purchase-range
  midpoints of MXN 2,166 in 15 short forms and a MXN 2,095 mean in 10 complete forms.
- Data México reports 14,693 students for Universidad Panamericana overall in 2022. This
  is not a current UP CDMX enrollment count and is not used as TAM, SAM or demand.
- The 11.31% loss assumption is informed by external delinquency context, but IMORA is
  not the same measure as realized net credit loss. It remains a budget assumption, not
  PagaFácil performance.
- The zero SPEI collection cost is a base-case assumption. CONDUSEF reports that
  transaction pricing varies by institution and service; zero is not a provider quote.
- Bank economics, fees, receivable ownership and legal/compliance responsibilities remain
  subject to an actual agreement and qualified legal review.

See `SPEC.md` for the methodology and limitations, `DECISIONS.md` for superseding choices,
and `BITACORA.md` for the update history.

## What the demo shows

1. Sign in to an invented student account and open the campus bookstore checkout.
2. Compare 3-, 6-, 9- and 12-month schedules before accepting.
3. See interest, total repayment, the declining installment schedule and an effective
   annual rate reference (not the official CAT).
4. See a demo eligibility decision based on total unpaid principal across loans and
   combined monthly installments against an assumed 30% income cap.
5. Accept a simulated loan, review the amount owed and due dates, and mark installments
   paid. Overdue status is automatic; unpaid installments become defaulted after more than
   45 calendar days past due.

The business concept is planned around working with a bank partner, but no partner has
been selected or contracted and the demo does not connect to a bank, credit bureau,
payment processor or KYC provider. No real personal data is used. The user interface is
not a lending offer.

## Run locally

Requirements: Python 3.11 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export TOTP_ENCRYPTION_KEY="paste-a-generated-Fernet-key-here"
python -m src.seed
python -m src.app
```

Generate a Fernet key once with
`python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`.
Keep the same key outside the repository and configure it before seeding and every app
start. Do not put it in `.env`, source control or the database. Losing or changing the key
makes stored authenticator secrets unreadable.

Open the local URL printed by Flask. If port 5000 is busy, run
`flask --app src.app run --port 5001`.

The seed command creates `pagafacil.db` with invented users, merchant, sample history and
encrypted TOTP secrets. It prints each test password and a terminal QR for the authenticator
app to scan. Keep the terminal output private because each QR contains that account's TOTP
setup secret. Existing databases gain the new column, but do not generate new QR codes for
existing accounts. Set `PAGAFACIL_DB` to a new path and run the seed again if a new demo
database is needed; do not delete a database you need to preserve.

Environment variables:

- `SECRET_KEY`: stable signing key for the session cookie. If unset, a random key is
  generated on each app start.
- `TOTP_ENCRYPTION_KEY`: stable Fernet key used to encrypt TOTP secrets; required for
  seeding and second-factor verification.
- `PAGAFACIL_DB`: database file path. Defaults to `pagafacil.db`.
- `LEON_PASSWORD` and `ANA_PASSWORD`: test-account passwords during seeding. If unset,
  random passwords are generated and printed once.

## Test accounts and demo

- `leon`: León Lara, no loans initially.
- `ana`: Ana Mora, with a defaulted loan and a recent loan to demonstrate history.

### Instructor access checklist

1. Start the demo server on the computer that will host the demonstration and share the
   correct URL. A `127.0.0.1` or `localhost` URL works only on that same computer; it is
   not a public link for instructors on other devices.
2. Provide the demo username and password to instructors separately from this repository.
   The seed prints passwords once when it creates a new database.
3. Before the demonstration, make sure the authenticator account for the demo user is
   available to the person signing in. The login requires a current six-digit TOTP code;
   the QR setup code is shown only when a new demo database is seeded. Do not send QR
   setup codes or authenticator secrets in a public channel.
4. On the sign-in page, instructors can expand “Instructor demo access guide” for the same
   steps. After signing in, use the checkout page to compare terms and review the simulated
   loan flow. No real payment is made.

Try this flow:

1. Sign in as `leon`. The MXN 2,200 example cart shows all four terms.
2. Accept six months. The app records a MXN 2,068 simulated payout and six decreasing
   installments totaling MXN 2,777.50.
3. Mark an installment paid or, after its due date, late.
4. Enter a MXN 5,000 cart. The three-month plan is rejected because its first payment is
   MXN 2,041.67, above 30% of León's assumed MXN 6,000 income; longer plans are approved.
5. Enter a cart over MXN 6,500 to show rejection by the credit limit.
6. Sign in as `ana` to see the seeded defaulted loan.
7. While signed in as `leon`, try opening Ana's loan. The app returns 404.

## Simulated services and security

- The merchant payout is a database record; no money moves.
- Credit approval uses the project's own demo rules, including cumulative unpaid principal
  and combined scheduled installments; no credit bureau is queried.
- Payments are marked manually in the demo; overdue status is calculated automatically.
  No payment processor or bank is connected.
- No KYC or identity verification is performed; all data is invented.
- Passwords are stored as hashes. Loan pages and payment actions are limited to the
  signed-in user's loans. Forms use CSRF tokens, and amounts are recalculated on the server.
- Sign-in requires a password and a six-digit TOTP code from an external authenticator app.
  TOTP secrets are encrypted with `TOTP_ENCRYPTION_KEY`. The prototype has no recovery
  codes or login rate limiting.
- Draft privacy and cookie notices are available from the footer. The app uses a Flask
  session cookie for authentication and CSRF. These drafts are not legal advice or final
  notices; hosting-provider behavior and applicable disclosures remain TODO-verify.
- No credentials or secret keys are stored in the repository.

## Tests

With the virtual environment active, run:

```sh
python -m pytest
```

The suite checks pricing schedules, app flows, loan tracking and formula evaluation for
the current financial-model workbook. Excel may recalculate cached display values when
the workbook is opened.

## Project files

- `SPEC.md`: current scope, pricing, unit economics and evidence limits
- `AGENTS.md`: project rules for AI assistance
- `DECISIONS.md`: chronological decisions; new entries supersede old ones
- `BITACORA.md`: work and review log
- `PROJECT_METHOD.md`: course method
