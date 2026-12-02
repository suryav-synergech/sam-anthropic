# CRITIQUE - lsrpa-commercial-multifamily-residential-score

Build-time report. Never read at runtime.

## 1. Weight-sum table (check A)

| Group | Rules | Rule weights | Sum |
|---|---|---|---|
| RG-CONS | R-INS, R-MKT, R-TAX, R-VIOL, R-OCC, R-COND, R-CLS, R-COV, R-INSP, R-DOCS | 10% each | 100% |

| Across groups | Weight |
|---|---|
| RG-CONS | 100% |
| Total | 100% |

The guideline states no preference among factors, so weights are equal. Only one group exists because the manual gives no suitability signal beyond eligibility and document requirements (see section 10).

## 2. Per-rule integrity (check B)

Every score and weight below is **designed, not sourced**. The thresholds that drive each rule are sourced from the manual.

| Rule | Category | Branch scores (all within 0-100) | Unknown branch | Sourced threshold / trace | Scores and weights |
|---|---|---|---|---|---|
| R-INS | boolean | 100 / 50 | INDETERMINATE -> 50 | p.1 | designed |
| R-MKT | tiered-numeric | 100 / 75 / 50 | each INDETERMINATE counted | p.1 item 1 (three declinations, no valid offer) | designed |
| R-TAX | boolean | 100 / 50 | INDETERMINATE -> 50 | p.2 item 2 | designed |
| R-VIOL | boolean | 100 / 50 | INDETERMINATE -> 50 | p.2 item 3 | designed |
| R-OCC | tiered-numeric | 100 / 75 / 50 | each INDETERMINATE counted | p.2 items 4-5 (75%) | designed |
| R-COND | boolean | 100 / 50 | INDETERMINATE -> 50 | p.10 | designed |
| R-CLS | tiered-numeric | 100 / 75 / 50 | each INDETERMINATE counted | pp.2-3 | designed |
| R-COV | boolean | 100 / 50 | INDETERMINATE -> 50 | p.9 (90% of actual cash value) | designed |
| R-INSP | boolean | 100 / 50 | INDETERMINATE -> 50 | p.5 | designed |
| R-DOCS | tiered-numeric | 100 / 90 / 80 / 70 / 60 / 55 / 50 | count undeterminable -> 50 | p.5 (3 years loss runs, 90-day photos) | designed |

Checks: no branch scores 0; every rule has a branch for each status combination; no numeric threshold appears in the skill that is not in the manual (75%, 90%, 3 years, 90 days, 20 years appear only as quoted provisions). No prose states a count of rules or constraints. R-DOCS has seven branches (0 to 6 missing, with 6 and "undeterminable" sharing 50) and the six listed documents match the six items on p.5; the count of items is implicit in the list, not stated as a number.

## 3. Referral-trigger inventory (check C)

All eleven referral indicators in the companion match skill (`LSRPA-RF-ROOF-001`, `POOL`, `SPRK`, `EXTG`, `PLAY`, `SECU`, `STRS`, `DISR`, `LIAB`, `MISR`, `LIFE`) are listed in the skill's neutral table and read by no rule. Deductibles, premium, policy fee, payment plans and limits of liability are explicitly not scored.

## 4. Facet to owning-group map (check E)

| Facet | Owner |
|---|---|
| Current insurance | R-INS |
| Declinations, valid offer | R-MKT |
| Taxes and charges | R-TAX |
| Code-violation notice | R-VIOL |
| Occupancy, repair or renovation | R-OCC |
| Habitable, condemned, demolition | R-COND |
| Risk type, class codes | R-CLS |
| Coverage amount vs actual cash value | R-COV |
| Inspection consent | R-INSP |
| Quote documents (presence only) | R-DOCS |

Every match constraint (12 hard, 1 soft) maps to exactly one rule. No facet is scored twice; R-DOCS counts the declination document as a document only while R-MKT scores declination substance.

## 5. Self-test submissions (check H), computed by hand

Rule order: R-INS, R-MKT, R-TAX, R-VIOL, R-OCC, R-COND, R-CLS, R-COV, R-INSP, R-DOCS.

**(i) Complete, clean.** All PASS, no missing documents. Scores 100 x 10. Sum = 10 x 10 = 100. final_score = 100*100% = 100 -> 100. Strong fit.

**(ii) Eligible, sparse.** PASS: INS, DECL, TAX, OCC, COND, TYPE. INDETERMINATE: OFFER, VIOL, REPAIR, CLASS, COV, INSP. Two documents missing.
Scores: INS 100, MKT 75, TAX 100, VIOL 50, OCC 75, COND 100, CLS 75, COV 50, INSP 50, DOCS 80.
RG-CONS = 10 + 7.5 + 10 + 5 + 7.5 + 10 + 7.5 + 5 + 5 + 8 = 75.5. final_score = 75.5*100% = 75.5 -> 76 (.5 rounds up). The narrative attributes the drag to data gaps (VIOL, COV, INSP at 50), not adverse signals.

**(iii) Referral twin.** (ii) plus `LSRPA-RF-POOL-001`. No rule reads referral indicators, so every rule score is unchanged. final_score = 76, identical to (ii). Equality holds; no referral leakage.

Not hand-traced: a submission with a weak R-DOCS count of 6 (all missing) beyond reading the table branch.

## 6. Cross-reference proof (check I)

Match-skill ID inventory extracted by script from `SKILL.md`: 12 hard, 1 soft, 11 referral. Every ID cited in the score skill was found in that inventory and every hard and soft ID is mapped.

| Score rule | "Maps to" ID | Found verbatim in companion match? | Match-skill location |
|---|---|---|---|
| R-INS | LSRPA-HC-INS-001 | Yes | Hard constraints |
| R-MKT | LSRPA-HC-DECL-001, LSRPA-HC-OFFER-001 | Yes, Yes | Hard constraints |
| R-TAX | LSRPA-HC-TAX-001 | Yes | Hard constraints |
| R-VIOL | LSRPA-HC-VIOL-001 | Yes | Hard constraints |
| R-OCC | LSRPA-HC-OCC-001, LSRPA-HC-REPAIR-001 | Yes, Yes | Hard constraints |
| R-COND | LSRPA-HC-COND-001 | Yes | Hard constraints |
| R-CLS | LSRPA-HC-TYPE-001, LSRPA-HC-CLASS-001 | Yes, Yes | Hard constraints |
| R-COV | LSRPA-HC-COV-001 | Yes | Hard constraints |
| R-INSP | LSRPA-HC-INSP-001 | Yes | Hard constraints |
| R-DOCS | LSRPA-SC-DOCS-001 | Yes | Soft constraint |

## 7. Amendments, addenda, overrides inside the guideline

None found.

## 8. Frontmatter limits (check J, measured by script)

| Field | Measured | Limit |
|---|---|---|
| `name` | 46 chars | 64 |
| `description` (single line) | 689 chars | 1024 |

`name` equals the folder name; no consecutive hyphens.

## 9. Format conformance (check K)

Hand-verified (and scripted where noted):

1. Metadata values are all scalars; `version` is the quoted `"0.1"`.
2. One `#` H1; the five required `##` sections are present: How to use this skill, Rule groups and weights, Final score, Output format, Worked example.
3. `### RG-CONS Constraints (weight 100%)` matches `RG-CONS x 1.00` in Final score. Every example `Score` is an integer in 0..100.
4. Each rule ID appears as a bare ID-only cell once (the "Rule" column uses R- names; match IDs appear in backticks in the "Maps to" column once per row and in the referral table once each; no ID is bare in two rows).
5. Output block has `ScoreNarrative`, `ScoreCalculationDetails`, `Score`; every example has the same three keys in that order. All three fenced `json` blocks parse (scripted).
6. `skills-ref validate`: **not run** (not installed). 158 lines, under 500; no `references/` folder; ASCII only (scripted).

## 10. Source inventory and provisions not scored

- Guideline: `Commercial_Multifamily_Residential_Program___Underwriting_Manual.pdf`, 11 pages, read from the text layer (`pdftotext`). Page-image fallback not exercised (`pdftoppm` missing). No exclusion requested. No unreadable content.
- Companion match skill exists and was read.
- Reviewed, not scored: deductibles, premium, policy fee, payment plans, manual premium revision (out of scope by rule); limits of liability (describe coverage, no suitability signal); binding authority, transfer, policy period, cancellation, refusal to renew, appeals, underwriting report (process); the coverage forms list.
- **Not graded above the floor:** occupancy above 75% and roof age (referral-governed) give no sourced suitability gradient, so they do not raise or lower the score. This is why the score measures constraint confirmation and document completeness only.

## 11. Open items for the user

- Calibrate every designed value: 100/50 for boolean rules, 100/75/50 for paired rules, the R-DOCS ladder (100/90/80/70/60/55/50), and equal 10% weights.
- No sourced fit bands; the skill uses only qualitative CONFIRMED FIT / CONDITIONAL FIT wording.
- Input contract assumed from the prompt (`HardConstraintsResult` with `Match` true, `PASS` or `INDETERMINATE` only).
- Decide whether a graded occupancy or loss-history signal is wanted; the manual gives none, so none was designed.
- Confirm the R-VIOL treatment (see match critique, judgement call 3).
- No weight change was considered or made.

## 12. Final disposition

**PROVISIONAL.** Weights sum, cross-references resolve, arithmetic is exact and the referral twin matches, but `skills-ref` was not run and all scores and weights are designed values awaiting calibration.
