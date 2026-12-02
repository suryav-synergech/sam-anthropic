---
name: lsrpa-commercial-multifamily-residential-score
description: Calculates a 0-100 match-strength Score for a commercial multifamily submission that already matched the Lone Star Residual Property Association (LSRPA) Commercial Multifamily Residential Program (Underwriting Manual, Dec 1, 2026), based on how fully the eligibility constraints are confirmed, and returns a JSON score narrative with calculation details. Use after lsrpa-commercial-multifamily-residential-match returns MATCH - Confirmed or MATCH - Conditional (HardConstraintsResult.Match is true), or when the user asks to score an LSRPA submission. Measures match strength only and never decides match vs not-match; deductible, SIR, premium and referral indicators never move the score.
metadata:
  display_name: "LSRPA Commercial Multifamily Residential Program - Score"
  program_name: "Lone Star Residual Property Association Commercial Multifamily Residential Program"
  source_guideline: "Commercial_Multifamily_Residential_Program___Underwriting_Manual.pdf"
  version: "0.1"
  companion_match_skill: "lsrpa-commercial-multifamily-residential-match"
---

# LSRPA Commercial Multifamily Residential Program - Score Skill

## How to use this skill

1. Read the submission json. Eligibility is decided upstream: `HardConstraintsResult.Match` is always `true`. Do not re-evaluate, re-derive or recompute any hard constraint, and do not restate or change `Match`.
2. Take each hard constraint's `Status` exactly as given. It is `PASS` or `INDETERMINATE` only. A hard constraint absent from the `HardConstraints` array counts as `INDETERMINATE`.
3. Take the soft constraint's result from the `SoftConstraints` array carried with the submission, and the required-document list from `documents_provided` if present.
4. Score each rule in the "Rule groups and weights" section, roll up with the "Final score" formula, and return the "Output format" below.
5. Never score deductible, SIR, premium, policy fee, payment plan or limits of liability. They do not move the score in either direction.
6. `ReferralIndicators` in the input are score-neutral. Read them for the narrative only.

Statuses: `PASS` means the constraint is confirmed. `INDETERMINATE` means required information is missing, so the constraint scores lower than a confirmed `PASS`. A placeholder or default value ("N/A", "TBD", "unknown", an empty list) is not evidence; treat it as missing.

No fit bands are stated in the guideline, so this skill names none and uses no numeric band edges.

## Rule groups and weights

The group below carries the full 100%, and every rule inside it carries an equal 10% weight, because the guideline states no preference among its factors. All scores below are **designed, not sourced**: the guideline gives no weights or scores. They are listed as open items for calibration.

### RG-CONS Constraints (weight 100%)

Every rule has a score in 0-100 and an `unknown` path. No rule scores 0 for missing data. A tiered rule counts the `INDETERMINATE` results among the constraints it maps to.

| Rule | Category | Maps to (match-skill rule) | Scoring | Weight | Guideline basis (printed page) |
|---|---|---|---|---|---|
| R-INS | boolean | `LSRPA-HC-INS-001` | PASS -> 100; INDETERMINATE -> 50 | 10% | p.1, not currently insured by an authorized insurer |
| R-MKT | tiered-numeric | `LSRPA-HC-DECL-001`, `LSRPA-HC-OFFER-001` | both PASS -> 100; exactly one INDETERMINATE -> 75; both INDETERMINATE -> 50 | 10% | p.1, item 1: declinations and no valid offer |
| R-TAX | boolean | `LSRPA-HC-TAX-001` | PASS -> 100; INDETERMINATE -> 50 | 10% | p.2, item 2: taxes and charges |
| R-VIOL | boolean | `LSRPA-HC-VIOL-001` | PASS -> 100; INDETERMINATE -> 50 | 10% | p.2, item 3: written code-violation notice |
| R-OCC | tiered-numeric | `LSRPA-HC-OCC-001`, `LSRPA-HC-REPAIR-001` | both PASS -> 100; exactly one INDETERMINATE -> 75; both INDETERMINATE -> 50 | 10% | p.2, items 4-5: at least 75% occupied, not under repair |
| R-COND | boolean | `LSRPA-HC-COND-001` | PASS -> 100; INDETERMINATE -> 50 | 10% | p.10, Condition of the Structure |
| R-CLS | tiered-numeric | `LSRPA-HC-TYPE-001`, `LSRPA-HC-CLASS-001` | both PASS -> 100; exactly one INDETERMINATE -> 75; both INDETERMINATE -> 50 | 10% | pp.2-3, Eligible Commercial Risks |
| R-COV | boolean | `LSRPA-HC-COV-001` | PASS -> 100; INDETERMINATE -> 50 | 10% | p.9, minimum coverage amount |
| R-INSP | boolean | `LSRPA-HC-INSP-001` | PASS -> 100; INDETERMINATE -> 50 | 10% | p.5, Binding of Coverage |
| R-DOCS | tiered-numeric | `LSRPA-SC-DOCS-001` | missing documents: 0 -> 100; 1 -> 90; 2 -> 80; 3 -> 70; 4 -> 60; 5 -> 55; all missing, or the count cannot be determined -> 50 | 10% | p.5, Submission Requirements for Quote |

Rule notes:

- **R-DOCS** counts how many of these required quote documents are not supplied: declinations of coverage from three standard market carriers; current rent roll showing occupancy by building; statement of values for all buildings and structures; replacement cost valuation for each building or structure; loss runs for the last 3 years; photos of each building's exterior and roof dated within 90 days. Read the count from `documents_provided`. If that field is absent, use the soft constraint's `Narrative`. If the count still cannot be determined, use the last branch. A photo set shown to be dated more than 90 days before submission counts as not supplied. This rule scores document presence only. The declination substance is already scored in R-MKT, so the declination document is counted here only as a document.
- **Facet ownership.** Each submission facet is scored by exactly one rule. Grouping in R-MKT, R-OCC and R-CLS follows the guideline's own grouping (items listed together) and keeps the rule weights equal.
- **Branch coverage.** Every status combination reaches exactly one branch in every rule: a boolean rule has two, and each paired rule has three (zero, one or two `INDETERMINATE`).
- **Occupancy is not graded.** The guideline sets a 75% floor and no preference above it, so a higher occupancy percentage does not raise R-OCC. Only the status of the match constraint is read.

## Referral triggers and provisions not scored

Referral indicators from the match skill are score-neutral. None appears in any rule above; a submission value that triggers one scores identically to the same field unknown.

| Referral indicator | Provision | Why neutral |
|---|---|---|
| `LSRPA-RF-ROOF-001` | Roof with existing damage, deterioration or older than 20 years (p.10) | "may not be acceptable"; discretionary, no objective test |
| `LSRPA-RF-POOL-001` | Pool not fenced with self-closing, self-latching gates (p.10) | Referral indicator in the companion match skill |
| `LSRPA-RF-SPRK-001` | Sprinkler system not maintained, working or inspected (p.10) | Referral indicator in the companion match skill |
| `LSRPA-RF-EXTG-001` | Fire extinguishers not accessible (p.10) | Referral indicator in the companion match skill |
| `LSRPA-RF-PLAY-001` | Playground or fitness equipment not maintained (p.10) | Referral indicator in the companion match skill |
| `LSRPA-RF-SECU-001` | Common areas not secured (p.10) | Referral indicator in the companion match skill |
| `LSRPA-RF-STRS-001` | Stairways, balconies or walkways in disrepair (p.10) | Referral indicator in the companion match skill |
| `LSRPA-RF-DISR-001` | Property in disrepair or with existing damage (p.9) | "may lead to underwriting action"; discretionary |
| `LSRPA-RF-LIAB-001` | Excessive or unusual liability exposure (p.9) | "may lead to underwriting action"; discretionary |
| `LSRPA-RF-MISR-001` | Material misrepresentation indicated (p.9) | "may lead to underwriting action"; discretionary |
| `LSRPA-RF-LIFE-001` | Life-safety issue (p.10) | "may lead to underwriting action"; discretionary |

Not scored, by rule: deductibles (wind or hail and all other perils), premium, policy fee and premium payment plans (pp.4-6), limits of liability (p.4), binding authority, cancellation, non-renewal, transfer, policy period and appeal provisions, and the underwriting report.

## Final score

`Score` is a two-level weighted sum, rounded to the nearest integer (a value ending in exactly .5 rounds up).

- Rule group: `RG-CONS = sum(rule_score x rule_weight%)` over the rules in the table. Rule weights sum to 100%.
- Roll-up: `final_score = RG-CONS x 1.00`. Rule-group weights sum to 100%.
- `Score` is an integer in 0 to 100. Every rule score is in 0 to 100 and weights are positive and sum to 100%, so the total cannot leave that range.

Fit wording for the narrative is qualitative and not tied to numeric edges: use **CONFIRMED FIT** when no hard constraint is `INDETERMINATE` and no required document is missing, otherwise **CONDITIONAL FIT**.

## Output format

Return a single JSON object with fields in this order - `ScoreNarrative`, `ScoreCalculationDetails`, `Score`.

- `ScoreNarrative` - array of strings, **MANDATORY when Match=true**: omitting this field or emitting it null/empty is a critical error. MUST contain exactly three entries in order: a string starting with "Lifters:", a string starting with "Drags:", and a string starting with "Final:" stating the score as "<final_score>/100" (the number MUST equal `Score`).
- `ScoreCalculationDetails` - non-empty array of strings: one string per rule group in the form `<RG-ID> = (<rule_score>*<rule_weight%>) + ... = <rule_group_score>`, then a final string `final_score = (<rule_group_score>*<rule_group_weight%>) = <pre-rounding value> -> <rounded final_score>`. ASCII only: `*` and `->`.
- `Score` - integer, 0 to 100, equal to the rounded value in the final string.
- No other field is emitted.

```json
{
  "ScoreNarrative": [
    "Lifters: <top group/rule contributions that raised the score, each with its sub-score>.",
    "Drags: <top group/rule contributions that lowered the score, each with its sub-score>.",
    "Final: <score>/100 <fit wording>. <one-line rationale tying the score to signal vs data gaps>."
  ],
  "ScoreCalculationDetails": [
    "<RG-ID> = (<rule_score>*<rule_weight%>) + ... = <rule_group_score>",
    "final_score = (<rule_group_score>*<rule_group_weight%>) = <pre-rounding value> -> <final_score>"
  ],
  "Score": 0
}
```

## Verification pass

Before returning, check each item and fix anything that fails. Repeat until every item passes.

- [ ] All ten rules were scored, each from the status of exactly the constraints it maps to.
- [ ] Each rule score is a value its table row allows (no interpolated or invented scores).
- [ ] Recomputed `RG-CONS` equals the sum in `ScoreCalculationDetails`, and `Score` equals the rounded value (.5 rounds up).
- [ ] `ScoreNarrative` has exactly three entries starting "Lifters:", "Drags:", "Final:", and the number in "Final:" equals `Score`.
- [ ] No referral indicator, deductible, premium or limit of liability influenced any rule score.
- [ ] Output contains only `ScoreNarrative`, `ScoreCalculationDetails` and `Score`, in that order.

## Worked example

All values are synthetic. Rule order in each calculation line: R-INS, R-MKT, R-TAX, R-VIOL, R-OCC, R-COND, R-CLS, R-COV, R-INSP, R-DOCS.

**(i) Complete and clean.** Every hard constraint `PASS`, soft constraint `PASS`, no missing documents. Every rule scores 100.

```json
{
  "ScoreNarrative": [
    "Lifters: RG-CONS (100 -- every eligibility constraint confirmed and every required quote document supplied).",
    "Drags: none -- no rule scored below 100.",
    "Final: 100/100 CONFIRMED FIT. All eligibility information confirmed; no data gaps."
  ],
  "ScoreCalculationDetails": [
    "RG-CONS = (100*10%) + (100*10%) + (100*10%) + (100*10%) + (100*10%) + (100*10%) + (100*10%) + (100*10%) + (100*10%) + (100*10%) = 100",
    "final_score = (100*100%) = 100 -> 100"
  ],
  "Score": 100
}
```

**(ii) Eligible but sparse.** Match is true. `PASS`: current insurance, declinations, taxes, occupancy, habitability, risk type. `INDETERMINATE`: offers, violation notice, repair status, class code, coverage amount, inspection consent. Two required documents missing. Rule scores: R-INS 100, R-MKT 75 (offers only), R-TAX 100, R-VIOL 50, R-OCC 75 (repair status only), R-COND 100, R-CLS 75 (class code only), R-COV 50, R-INSP 50, R-DOCS 80 (two missing).

```json
{
  "ScoreNarrative": [
    "Lifters: R-INS (100 -- not currently insured confirmed), R-TAX (100 -- no outstanding taxes confirmed), R-COND (100 -- habitable, not condemned), R-DOCS (80 -- two required documents missing).",
    "Drags: R-VIOL (50 -- violation-notice status not supplied), R-COV (50 -- actual cash value not supplied), R-INSP (50 -- inspection consent not supplied).",
    "Final: 76/100 CONDITIONAL FIT. No adverse signals; score held back by unconfirmed eligibility information and two missing quote documents."
  ],
  "ScoreCalculationDetails": [
    "RG-CONS = (100*10%) + (75*10%) + (100*10%) + (50*10%) + (75*10%) + (100*10%) + (75*10%) + (50*10%) + (50*10%) + (80*10%) = 75.5",
    "final_score = (75.5*100%) = 75.5 -> 76"
  ],
  "Score": 76
}
```

**(iii) Referral twin.** Take submission (ii) and add `LSRPA-RF-POOL-001` to its `ReferralIndicators` (an unfenced pool). No rule reads referral indicators, so every rule scores as in (ii) and the output is identical to (ii), including `Score` 76. A referral trigger never moves the score.
