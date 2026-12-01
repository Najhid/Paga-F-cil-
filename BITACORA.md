# Bitacora: PagaFácil

One entry per work session. Three lines is enough. This is graded at every entrega and it is your audit trail for the live defense.

Template:

## <date> · <who worked>
- Goal: <what we set out to do>
- AI did: <what the agent generated or changed, which tool and model>
- We decided: <what we accepted, rejected or changed, and why>
- Reviewer flags: <what the reviewer report raised, and what we did about it>

---

## 2026-11-20 · Najhid + Luciano
- Goal: close the final market, interview and evidence-gap documentation for the BNPL prototype.
- AI did: Copilot finalized the MXN 2,500 central ticket, MXN 2,500–4,000 planning range, public Kueski Pay/Aplazo references, workbook evidence registers and the 25-interview source classification.
- We decided: retain 14,693 only as institution-wide 2022 context, keep the ticket range as an unmeasured planning scenario, and classify remaining operational inputs as evidence requirements rather than project facts.
- Reviewer flags: no unresolved formula failures; 69 tests pass after the final workbook updates.

## 2026-11-03 · Najhid + Luciano
- Goal: restart the project with a clean structure: fix the unit economics and write the SPEC and AGENTS files for PagaFácil (BNPL for university students).
- AI did: Claude (claude.ai, agent mode an Copilot agent mode) reviewed our deck and the course templates, found inconsistencies in the numbers (payback, ARPU, flat 2% monthly rate), recomputed effective annual rates and contribution per loan, and drafted SPEC.md and AGENTS.md. Copilot suggested the commit message for the SPEC.
- We decided: kept the BNPL idea and León Lara as the user; accepted the new assumptions (ticket $2,500, 4% merchant fee, 10% cost of funds, 5% default, $40 servicing, CAC $180, 3 loans per customer); pasted the SPEC directly in GitHub because we could not make the change from VS Code yet; the 3-month plan is still an open decision (almost no margin).
- Reviewer flags: none yet, the reviewer is not set up. Regulatory figures in SPEC are marked TODO-verify.

## 2026-11-05 · Najhid + Luciano
- Goal: finish the project's context and configuration files before writing any code (DECISIONS, README skeleton, .gitignore, VS Code settings, reviewer agent).
- AI did: Claude Sonnet 5.5 and Copilot (claude.ai chat, agent mode) drafted DECISIONS.md, a README.md skeleton with the run commands left as TODO because no code exists yet, and a .gitignore that keeps .env out of the repo. It adapted the course templates for .vscode/settings.json (added python3 commands for Mac) and for the reviewer agent (.github/agents/reviewer.agent.md), and walked us through uploading files to GitHub with a branch and a pull request.
- We decided: to add the files through pull requests so both partners approve. Per the partners' later clarification, Luciano reviewed and approved these files locally on Najhid's computer; this was not a GitHub pull-request review, and the files were added to the repository outside that intended PR workflow. We will review the open points one by one next (3-month plan, maximum installment-to-income share, CAT disclosure, reviewer file path, the professor's eight rules, and the approval row in SPEC.md).
- Reviewer flags: none, the reviewer has not run yet because there is no code to review.
- Correction to the 2026-11-03 entry: the chat tool was Claude Sonnet 5.5.

## 2026-11-10 · Najhid + Luciano
- Goal: close the repo and tooling items from our review checklist (file names, VS Code settings, reviewer agent) so the project is ready to start building.
- AI did: Claude Sonnet 5.5 guided us step by step: it spotted wrongly named files (Agent.md, Decisions.md, Reviewer.Agent without .md and outside .github/agents/), an unclosed brace in .vscode/settings.json, and reviewer tool names that no longer exist in our VS Code version (codebase, search, changes, findTestFiles); it suggested replacing them with read-only tools (view, grep, glob, rg). GitHub Copilot Code Review commented on settings.json, and Copilot Chat in VS Code (model selector showed "Copilot Fusion, Standard") helped us check the reviewer agent file. The reviewer agent itself ran for the first time on settings.json.
- We decided: renamed the files to AGENTS.md, DECISIONS.md and .github/agents/reviewer.agent.md; closed the missing brace in settings.json; replaced the reviewer's tools with read-only ones, so it still cannot edit files or run commands; applied Copilot's comment that explains "dial position 2 and 3", and did not apply the one that explains how to enable approve-everything, because course policy keeps that OFF on our laptops. Changes go through pull request for Luciano's approval.
- Reviewer flags: the reviewer returned STOP AND TALK because it had no diff to compare, and raised three findings on settings.json: (1) cat and Get-Content were auto-approved and could read .env, against AGENTS.md rule 5; (2) git add, commit, branch and checkout were auto-approved; (3) npm and pnpm test commands were auto-approved. We removed type, cat and Get-Content from the auto-approve list, removed checkout (kept add, commit, branch and restore --staged), and deleted the npm/pnpm line because the project uses Python (pytest stays auto-approved). Open limit: these settings only control terminal commands, so keeping the agent away from .env also depends on the rule in AGENTS.md.

## 2026-11-11 · Najhid + Luciano
- Goal: review the five repo documents for consistency and fix their formatting before we start coding.
- AI did: Claude Sonnet 5.5 and Copilot compared SPEC, DECISIONS, AGENTS, README and BITACORA against each other. It found that four files had lost their Markdown formatting when pasted, a stray upload link on the first line of SPEC.md, and DECISIONS.md still showing the 2% pricing after the SPEC moved to 4%. It recomputed the SPEC's 4% table (matches within about 1%). It regenerated AGENTS.md, DECISIONS.md and README.md with formatting restored, added the professors' working-style rules to AGENTS.md (professional context rewritten for our project) and drafted two DECISIONS lines for the 4% pricing.
- We decided: replaced the three files through a pull request and removed the stray link from SPEC.md; the old 2% line stays in DECISIONS.md because the log is append-only, and the new lines supersede it.
- Reviewer flags: reviewer not run on this change (documentation only). Claude flagged that the 4% price was chosen so every term recovers CAC, and that the 5% default assumption may be too low at about 113% effective annual rate; the sensitivity test in economics.py should vary price and default together. Numeric items stay with Luciano.
- Still open: approval rule (maximum installment share and credit limit), CAT disclosure, regulatory TODO-verify items.

## 2026-11-11 · Najhid
- Goal: implement the first checkout slice on `checkout-pricing`, showing the example cart's price across all four terms.
- AI did: Copilot added the Flask checkout page, Decimal-based pricing, monthly installment schedules, and tests under `src/`; updated README run instructions. All 15 tests pass.
- We decided: monthly due dates start one month after checkout on the same calendar day, using the month's last day when needed. The final installment absorbs cent rounding so scheduled payments equal the total.
- Reviewer flags: the reviewer identified the missing schedule and the possibility that rounded installments would not sum to the total; both were addressed and tested. CAT/effective annual rate remains TODO-verify per SPEC.md and is not included in this slice.

## 2026-11-14 · Najhid + Luciano
- Goal: apply the small fixes found in the repo review (money formatting, config comments, reviewer path decision) and add PROJECT_METHOD.md.
- AI did: Claude Sonnet 5.5 (claude.ai chat, not agent mode) reviewed the repo zip: it ran the 15 tests in a clean environment, recomputed prices and installment schedules, and found format_mxn showing $516.5 instead of $516.50, a duplicate SPEC2.md and missing comments in config.py. It gave us the code and comment changes step by step. <If Copilot applied or checked any of them, say exactly which and with what model.>
- We decided: added PROJECT_METHOD.md unchanged from the course version; fixed format_mxn and added two tests (17 tests pass); commented the constants in config.py; recorded in DECISIONS.md why the reviewer lives in .github/agents/. The minus sign in SPEC.md and the port change wait: the first until Luciano's updated SPEC is merged, the second only if the app fails to start.

## 2026-11-16 · Najhid + Luciano
- Goal: apply and verify the final core-flow changes for checkout, loans, installments and test-account isolation.
- AI did: Copilot in VS Code reviewed `final_push.zip`, integrated its Flask/SQLite flow, tests and docs, corrected the premature late-payment behavior in `src/loans.py`, and added regression tests. The selected model was not recorded in this session.
- We decided: both partners approved adding the SQLite users, merchant, loans and installments schema. We kept test credentials out of the repository and did not add dependencies.
- Reviewer flags: the ZIP allowed marking an installment late before its due date; the implementation now rejects that action and tests the future-due and overdue cases. No separate reviewer agent was run.

## 2026-11-16 · Najhid
- Goal: deploy the core flow to PythonAnywhere and verify the public test URL.
- AI did: Copilot guided the manual Flask deployment, configured the Python 3.11 virtual environment and WSGI import, and updated the README with the URL. No credentials or secret keys were added to the repository.
- We decided: use `https://najhid21.pythonanywhere.com` for the demo. The site loaded, León signed in, a six-month loan was recorded, and marking one installment paid reduced the displayed balance. PythonAnywhere's free site needs a monthly renewal; its dashboard showed a disable date of 2026-12-17.
- Reviewer flags: none. The deployed loan detail displayed 2026-11-17 as its creation date while the local date was 2026-11-16, so the server timezone/date difference remains to be checked.

## 2026-11-16 · Najhid + Luciano
- Goal: choose a conservative repeat-loan assumption for the financial model and update the unit-economics calculations.
- AI did: Copilot recalculated six-month lifetime contribution, LTV/CAC, CAC allocation and break-even sensitivity using the selected four-loan lifetime case.
- We decided: model 1 loan per customer per year for 4 years, or 4 lifetime loans, replacing the unsupported 24-loan case. At the six-month base term, estimated lifetime contribution before CAC is $1,660 and LTV/CAC is 8.3x; these remain assumption-based estimates.
- Reviewer flags: none. Five-year customer-acquisition, operating-cost, financing and valuation inputs are still needed before the complete Excel model can be populated.

## 2026-11-16 · Najhid
- Goal: create a financial-model workbook without presenting missing forecasts or valuation inputs as facts.
- AI did: Copilot generated `PagaFacil_Financial_Model.xlsx` with assumptions, five-year P&L, cash flow, unit economics and three valuation methods. It left unapproved forecasts and valuation inputs blank, added explanatory comments to formulas, and corrected the cash-flow proxy so borrower collections are not double-counted as P&L revenue. The selected model was not recorded.
- We decided: keep unresolved customer, cost, collection-timing and valuation assumptions blank until the team agrees on documented inputs. No project dependency was added.
- Reviewer flags: none. The workbook structure, 213 formulas and comments on every formula were checked with openpyxl; financial outputs still require the team's missing assumptions and spreadsheet recalculation.

## 2026-11-16 · Najhid
- Goal: add an initial customer-acquisition target to the financial model.
- AI did: Copilot entered a preliminary target of about 100 new students in Year 1 in the workbook and documented it in SPEC.md and DECISIONS.md. At the existing $200 CAC assumption, the workbook calculates $20,000 of acquisition expense.
- We decided: treat 100 as a team planning hypothesis, not a market forecast; leave Years 2 to 5 blank until an agreed growth basis exists.
- Reviewer flags: none. Workbook formulas and comments were revalidated; remaining forecasts and cost inputs are still open.

## 2026-11-16 · Najhid + Luciano
- Goal: extend the customer-acquisition scenario through Year 5 without assuming accelerated growth.
- AI did: Copilot updated the workbook and documentation to use 25 new students per year in Years 2 to 5, in addition to about 100 in Year 1.
- We decided: use 100 total additional customers spread evenly over Years 2 to 5. The scenario totals 200 new customers and implies $20,000 of acquisition expense in Year 1 plus $5,000 per year in Years 2 to 5 at the assumed $200 CAC. These are planning assumptions, not a market forecast.
- Reviewer flags: none. Workbook formulas continue to apply the four-year customer lifetime, so Year 1's cohort expires after Year 4.

## 2026-11-16 · Najhid + Luciano
- Goal: prevent double counting in the Year 1 fixed-cost budget.
- AI did: Copilot changed the workbook to treat the approximately $120,000 amount as the total fixed-cost envelope; any supplied personnel, technology, and legal allocations reduce the unallocated remainder.
- We decided: keep the $120,000 amount as an unverified aggregate, not as an extra cost above categories. Cost-category details remain pending.
- Reviewer flags: none. Formula comments and the budget-overrun check were validated. Under the six-month base case, Year 1 modeled EBITDA is -$98,500 before any costs beyond the assumed total fixed-cost envelope; this remains a planning result, not an observed outcome.

## 2026-11-16 · Najhid + Luciano
- Goal: allocate the Year 1 fixed-cost envelope using the team's revised estimates.
- AI did: Copilot added assumption inputs and workbook formulas for 25% personnel ($30,000), 50% technology ($60,000), and 25% office costs ($30,000) from the $120,000 total.
- We decided: treat the percentages as preliminary estimates; they do not establish market costs. Legal/regulatory costs are not separately budgeted, and the technology amount still needs to be split between setup and recurring expense.
- Reviewer flags: none. The three allocations reconcile to $120,000 and all 216 workbook formulas have explanatory comments.

## 2026-11-16 · Najhid + Luciano
- Goal: revise technology costs into setup and recurring components and keep the Year 1 budget internally consistent.
- AI did: Copilot updated the workbook and SPEC.md to use $45,000 one-time technology setup plus $25,000 recurring technology, while retaining $30,000 personnel and $30,000 office costs. Year 1 fixed costs therefore increase to $130,000; $25,000 technology expense is carried through Years 2 to 5.
- We decided: the estimates are preliminary; personnel and office recurrence and legal/regulatory costs remain unknown. The workbook no longer reports steady-state break-even until recurring fixed costs are defined.
- Reviewer flags: none. Year 1 amounts reconcile to $130,000, formulas and comments were validated, first-year cost-recovery values were recalculated, and the six-month Year 1 EBITDA estimate is -$108,500.

## 2026-11-16 · Najhid + Luciano
- Goal: revise the fixed-cost allocation to retain the $120,000 Year 1 total.
- AI did: Copilot updated the workbook and SPEC.md to use $25,000 personnel, $45,000 one-time technology setup, $25,000 recurring technology, and $25,000 office costs. Personnel, office and recurring technology are modeled through Years 2 to 5.
- We decided: this supersedes the $130,000 draft. Known recurring costs total $75,000 annually; legal/regulatory costs remain unbudgeted, so steady-state break-even stays pending.
- Reviewer flags: none. The Year 1 categories reconcile to $120,000, 228 workbook formulas have comments, first-year break-even values were recalculated, and six-month Year 1 EBITDA is -$98,500.

## 2026-11-16 · Najhid + Luciano
- Goal: add the current official regulatory fee that can be supported by a government source.
- AI did: Copilot checked CNBV's FAQ and the Cámara de Diputados 2026 update of amounts. It added MXN 34,229.19 for LFD Article 29, fraction XXVI as a potential Year 1 technical-opinion fee and updated the workbook, SPEC.md and DECISIONS.md.
- We decided: model the fee as a one-time Year 1 scenario expense, bringing modeled fixed costs to MXN 154,229.19. Applicability and renewal frequency remain TODO-verify; private legal counsel and ongoing compliance costs remain blank pending quotes.
- Reviewer flags: the CNBV FAQ still displays the 2016 fee of MXN 21,292. The official 2026 update lists MXN 34,229.19 for fraction XXVI; the workbook notes this discrepancy and does not treat the fee as a complete legal/compliance budget. Validation passed with 229 commented formulas; Year 1 break-even is 718 six-month loans, and steady-state break-even remains pending.

## 2026-11-16 · Najhid + Luciano
- Goal: calculate annual borrower collections and assign an illustrative funding mix in the financial model.
- AI did: Copilot added January/August origination-share inputs and formulas to the workbook. The formulas include all six installments for January originations, five for August originations in the same year, and the final August installment in the following year. It also set the required-capital split to 60% debt and 40% equity. SPEC.md and DECISIONS.md record both scenarios.
- We decided: use a 50% January and 50% August split for the six-month base case, and a 60% debt / 40% equity split only as an illustrative allocation. Collections are scheduled gross amounts before missed-payment effects; intra-year liquidity and actual payment dates remain unmodeled. Debt interest, term, fees, repayment schedule, and availability are also unknown and unmodeled.
- Reviewer flags: no separate reviewer run. Workbook formulas, comments and expected annual collection values were checked; the funding percentages total 100%. Recalculation in Excel or another spreadsheet engine remains to be confirmed.

## 2026-11-16 · Najhid + Luciano
- Goal: find source-backed public comparables for the workbook's valuation assumptions.
- AI did: Copilot reviewed Affirm and Sezzle SEC filings and Nasdaq closing prices. Their estimated equity market-capitalization/TTM-revenue ratios were 4.63x and 9.41x, respectively. It recorded the calculations and source URLs in SPEC.md and retained the valuation inputs as blank in the workbook.
- We decided: treat the listed companies as public-market context only. Their scale, geography, product mix and revenue basis differ from PagaFácil, and market capitalization/revenue is not the enterprise-value/revenue basis implied by the workbook formulas. Multiples and rates remain pending explicit team-approved assumptions.
- Reviewer flags: no separate reviewer run. SEC filing revenue/share counts and Nasdaq closing prices were checked; workbook formulas and valuation outputs were not recalculated in a spreadsheet engine.

## 2026-11-16 · Najhid + Luciano
- Goal: calculate the financial workbook from the project environment and fix any formula errors found.
- AI did: after both partners approved, Copilot added `formulas[excel]==1.3.4` to requirements.txt and added pytest coverage that evaluates every workbook formula, checks comments, and validates annual cash collections. The evaluator found `#VALUE!` in Valuation!D13:D15 when valuation inputs were blank; Copilot changed the formulas to guard blank inputs before doing arithmetic.
- We decided: keep unresolved valuation and future-year cash requirements blank. Use the project test suite to evaluate formulas in memory without replacing formulas or writing cached values into the workbook.
- Reviewer flags: the independent reviewer returned APPROVE with no findings. Validation passed: 3 targeted workbook tests and all 61 project tests; all 234 workbook formulas evaluate without spreadsheet errors and have comments.

## 2026-11-16 · Najhid + Luciano
- Goal: finish the approved financial-model scenario and document the remaining market and valuation limitations before commit/pull.
- AI did: Copilot changed León's invented monthly income from MXN 12,000 to MXN 6,000 in fresh seed data, fixtures and tests; added checkout coverage for the affordability rejection; and removed the obsolete `src/test approval.py` after approval. The workbook now includes the approved MXN 60,000 one-time Year 1 legal-counsel and MXN 30,000 annual compliance assumptions, with TODO-verify disclosures, plus annual ARPU, unmeasured churn and payback-timing disclosures. It adds the user-reported UP CDMX population range of 15,469 to 16,500, using 16,500 only as an unverified upper-bound scenario: assuming one MXN 2,500 six-month loan per student annually and 100% adoption yields MXN 41,250,000 financed volume and MXN 11,550,000 modeled gross revenue. The current forecast of 100, 125, 150, 175 and 100 active customers represents about 0.61%, 0.76%, 0.91%, 1.06% and 0.61% of that ceiling. Copilot also added an explicitly illustrative valuation scenario using 1.0x revenue/terminal multiples, a 35% annual discount rate and 50% VC target return, added one-variable sensitivities, and corrected investor ownership to use the 40% equity raise rather than total capital. SPEC.md, README.md and DECISIONS.md were updated with caveats; SPEC.md now lists the approved workbook-testing dependency.
- We decided: use MXN 6,000 only as León's invented test income. Treat legal counsel and compliance costs as unverified assumptions, not quotes. Use the high end of the user-reported student-count range only as a 100%-adoption ceiling, not TAM/SAM, eligible borrowers, demand or market share; the count's source, year and campus scope remain TODO-verify. The 10 reported interviews were finance students around October, year unknown; most reportedly lacked a credit card, but the exact count and interview method are not recorded, so this is not representative demand evidence. The valuation assumptions are an academic scenario, not market-derived inputs or fair value. Negative model outputs do not establish negative company worth. Do not invent acquisition funnels, borrower eligibility, or missing interview results.
- Reviewer flags: the independent reviewer returned APPROVE WITH FIXES. It asked for clearer separation of the equity raise from total funding, sensitivity behavior tests, consistent valuation status, and the workbook-testing dependency in SPEC.md. Those documentation and test issues were addressed. The reviewer did not execute the tests; local validation passed with 68 tests, and all 274 workbook formulas evaluate without spreadsheet errors and include explanatory comments.
- Pending: enrollment source/year/campus scope, interview count/method and willingness-to-borrow evidence, actual CAC and acquisition funnel, legal/compliance quotes, and lender terms. No commit, pull, push, or deployment was performed.

## 2026-11-16 · Copilot
- Goal: validate remaining market and financial inputs while leaving the pitch deck to Najhid.
- AI did: checked the official Data México profile for Universidad Panamericana, which reports 14,693 university-wide enrollments in 2022 but not a current UP CDMX campus count. Updated SPEC.md, README.md, and the workbook labels and notes so the user-reported 16,500 remains only an unverified scenario input, not verified campus enrollment or a market ceiling. Re-ran the project tests and recalculated the workbook formulas.
- We decided: no pitch deck was created at Najhid's request. Do not replace missing campus, interview, CAC, legal/compliance quote, lender, or founder information with invented values. Keep the 16,500 workbook input only for the existing illustrative scenario until its source, year, and scope are reconciled.
- Reviewer flags: no separate reviewer run. Validation passed with 68 tests; the workbook's 274 formulas evaluated without spreadsheet errors and include explanatory comments.
- Pending: a current UP CDMX campus enrollment source; interview records and willingness-to-borrow evidence; measured CAC and acquisition funnel; legal and compliance quotes; lender terms; founder roles and ownership; pitch deck; final demo and course submission.

## 2026-11-16 · Najhid + Copilot
- Goal: make the app feel like a student-facing PagaFácil product and clarify who makes the approval decision.
- AI did: integrated the user-provided logo, added a responsive visual system, and redesigned sign-in, checkout, payment-plan list and installment details. Updated the README and added a test that verifies the login page and local assets. Approval logic, data model, and dependencies were not changed.
- We decided: keep the one-role flow defined in SPEC.md. The student sees the offer and the server applies the automatic rule-based approval; signing in as León is only how the invented demo account is shown. No staff dashboard or manual underwriting flow was added.
- Reviewer flags: none. Initial UI tests identified existing text contracts; the revised labels preserve them. Validation passed with 69 tests, and Flask serves the CSS and logo successfully.
- Pending: inspect the screens in the browser and get Luciano's review before merging or presenting the visual change.

## 2026-11-20 · Najhid + Luciano
- Goal: finalize the market and interview data for the course submission.
- AI did: replaced the 16,500 and 10-interview scenarios with the official Data México institution-wide 2022 population figure of 14,693, the 25 real questionnaires, and the Kueski Pay and valuation conclusions supported by the course materials and public sources. Updated the workbook's population context, assumptions labels and expected financed-volume and revenue figures.
- We decided: no UP CDMX 2026 enrollment figure is available in the source reviewed, so the project will not present 6,763 or 14,693 as verified campus enrollment or TAM. The 25 interviews are real but limited to Finance and Law students in 3rd to 5th semester; they support product hypotheses only. The $2,500 ticket remains a planning assumption rather than an observed average.
- Reviewer flags: none for the finalized market labeling. The workbook formulas continue to use 14,693 only for a 100%-adoption context scenario.
- Validation: 69 tests pass, including workbook formula evaluation and the 14,693 population scenario.

## 2026-11-20 · Najhid + Copilot
- Goal: incorporate the supplied external-data compilation, keep Kueski as a competitor, and correct the financial model for PagaFácil's bank-partner structure.
- AI did: read the supplied report, checked the ENIGH 2024 values against INEGI, verified November 19 CETES/TIIE references in Banxico, reviewed current Kueski and Aplazo public product disclosures, and updated SPEC.md, README.md, DECISIONS.md and the financial workbook. It separated Kueski Pay from Kueski personal-loan pricing, added portfolio funding sensitivity, and removed the SOFOM fee and old capital split from the active bank-partner scenario.
- We decided: retain Kueski as a product/market competitor, not as a source of PagaFácil funding cost or credit-loss data. Keep portfolio-level loan economics as scenarios; do not report company EBITDA, break-even or valuation until the bank agreement defines revenue, funding and loss allocation and partner costs.
- Reviewer flags: the supplied 2.9%-3.5% bank-consumer IMOR range has no exact CNBV table, portfolio and observation date in the report, so it was excluded. The UP CDMX population estimates derived from new-entry shares or an undated mobile-page count were also excluded.

## 2026-11-20 · Najhid + Copilot
- Goal: finish wiring PagaFácil company economics to the bank-partner agreement inputs.
- AI did: updated the workbook P&L to calculate company compensation, allocated variable costs, partner/legal costs, contribution, EBITDA and status only from explicit bank-partner inputs; kept company break-even and valuation pending; documented formulas and added a populated-input formula test. Updated SPEC.md, README.md, DECISIONS.md and this log, and removed the unusable DPL News link from the source list.
- We decided: portfolio interest, merchant fees and public funding benchmarks remain sensitivity context, not PagaFácil revenue or funding costs. Unknown fields stay blank; a confirmed zero must be entered explicitly.
- Reviewer flags: no separate reviewer run. The complete test suite passes: 70 tests.

## 2026-11-20 · Najhid + Copilot
- Goal: deliver the project handoff to Luciano without keeping a handoff document in the repository.
- AI did: saved the five-page evidence and next-steps PDF to the local Downloads folder and removed the previously versioned PROJECT_HANDOFF.md in a separate pull request.
- We decided: keep the handoff PDF local; do not change financial assumptions or add the PDF to the repository.
- Reviewer flags: documentation-only change; the financial test suite most recently passed all 70 tests.

## 2026-11-30 - Najhid + Luciano
- Goal: update the supplied project copy to match the current V8 financial case and the corrections agreed in this session.
- AI did: replaced the archived workbook with the V8 model copy; updated the prototype pricing to 90% nominal annual interest on opening balance, equal-principal installments, MXN 2,200 demo ticket and 6% merchant fee; revised the README, SPEC, decision log and pitch deck, including its appendix. Documented installment-month accrual, the cash-loss timing adjustment, acquisition/onboarding in break-even, and the distinction between annual funding need and valuation.
- We decided: keep the current financial inputs as budget estimates and scenario outputs, not historical results or contracted terms. Retain the 80% approval rate but record that its source URL, population, criteria and denominator still need to be attached.
- Validation: 65 tests passed; the V8 workbook's 528 formulas evaluated without errors; pitch-deck text was re-extracted and checked for superseded active assumptions. The original ZIP was left unchanged.
- Follow-up: changed Valuation!B9 from "Priced equity" to "To be determined"; the cash-flow and valuation calculations were not changed.
- Pending: attach traceable sources and metric definitions for the approval and click-to-registration benchmarks; validate legal, partner, market and liquidity assumptions before real-world use.

## 2026-11-30 - Najhid + Luciano
- Decision: select priced equity as the intended company financing instrument, superseding the prior TBD choice.
- AI did: updated the workbook instrument label and clarified the choice in the README, SPEC, decision log and pitch deck. The 20% PagaFácil equity assumption remains specific to the loan book; no investor price or ownership percentage was added.
- Limitation: the model's valuation methods do not establish a defensible issue price. Pre-money valuation, share price, share class, round size, investor ownership and rights remain unagreed; the MXN 550,000 model funding requirement is not an investor offer.

## 2026-11-30 - Najhid + Luciano
- Decision: treat the 8.2% click-to-registration and 80% registration-to-approval rates solely as budget assumptions; no citation to a specific external benchmark is required for this projection.
- AI did: removed source-documentation requirements from the active README, SPEC, workbook input notes and pitch deck while retaining both numeric rates and the funnel calculation.
- Limitation: these are budget inputs, not measured PagaFácil conversions or campaign results.
- Supersedes the earlier pending item: no external reference or metric-definition documentation is required for these two budget inputs; earlier source-documentation notes are historical only.

## 2026-11-30 - Najhid + Luciano + Copilot
- Goal: integrate Luciano's V8 project ZIP into the repository while preserving the approved two-step sign-in.
- AI did: updated the workbook, pricing code, checkout copy, tests, README, SPEC and decisions to V8; retained TOTP authentication and encrypted secrets, then merged its setup requirements into the V8 docs and seed flow.
- We decided: use V8's 90% nominal annual rate, 6% merchant fee and MXN 2,200 demo ticket as current budget assumptions. The ZIP's later 4% pricing text is explicitly labeled as a superseded historical scenario, not a conflicting active assumption.
- Validation: the ZIP baseline passed 65 tests; after integrating TOTP, all 69 tests pass, including the 528-formula workbook checks. The existing pitch deck was preserved because it was not present in the ZIP.

## 2026-11-30 - Najhid + Luciano + Copilot
- Goal: add visible privacy and cookie information and assess whether TOTP should be replaced by message delivery.
- AI did: added public draft notice pages linked in the footer and tests for their content. Inspected the running auth design: it uses an external authenticator app and does not send codes by SMS or email.
- We decided: keep the current TOTP implementation until the professor's exact requirement confirms whether a message-delivery channel is required. Mark legal details and hosting-provider cookie behavior TODO-verify; do not claim regulatory compliance.
- Validation: 24 focused app and security tests pass, including the privacy/cookie notice routes and the existing TOTP flow.

## 2026-11-30 - Najhid + Luciano + Copilot
- Goal: make TOTP setup usable with Authy on iPhone.
- AI did: added locally rendered terminal QR codes containing each account's TOTP provisioning URI; added coverage ensuring the URI is encoded in the QR and the raw secret is not printed as plain text.
- We decided: use Authy's QR scanning from the Mac terminal; do not send setup secrets to a third-party QR generator. Both partners approved the QR dependency.
- Validation: all 71 tests pass, including the QR provisioning URI check; `git diff --check` passes.

## 2026-11-30 - Najhid + Luciano + Copilot
- Goal: make it easier for instructors to enter and navigate the demo.
- AI did: added an expandable step-by-step access guide to the sign-in page and documented server URL, separately shared credentials, and authenticator setup requirements in README.md; no credentials or TOTP secrets were added.
- We decided: instructors need a link to a running demo server, demo credentials shared separately, and access to the authenticator linked to the account.
- Validation: all 12 app tests pass; `git diff --check` passes.

## 2026-11-30 - Najhid + Luciano + Copilot
- Goal: prepare a local instructor demo package for use on separate computers.
- AI did: created a private ZIP in Downloads containing the current project source, a fresh invented SQLite demo database, and an offline Spanish HTML guide with account credentials, embedded TOTP QR codes, and the required encryption key. Existing databases, virtual environments, and environment files were excluded.
- We decided: distribute this package privately for the course demo only; do not commit or publish it because it contains all demo login factors.
- Validation: both bundled accounts passed password-plus-TOTP login checks; all 71 tests passed from an extracted copy of the package.

## 2026-11-30 - Najhid + Luciano + Copilot
- Goal: address instructor feedback on cumulative credit limits, payment visibility, scenario labels and project documentation.
- AI did: updated approval to check outstanding principal and combined monthly installments; revised checkout and loan screens to show plan costs, remaining balance and next payment; removed manual overdue marking; clarified the proposed bank-partner scenario and the limits of the conversion inputs in README.md and SPEC.md.
- We decided: the stated collaboration and review by Luciano took place locally on Najhid's computer. This does not claim that a GitHub pull request or GitHub review occurred.
- Validation: all 74 tests pass; `git diff --check` passes.
- Pending: pitch deck update by Luciano; no commit, push or deployment was made for this work.
