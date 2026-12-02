# CRITIQUE - lsrpa-commercial-multifamily-residential-match

Build-time report. Never read at runtime.

## 1. Source inventory

- Document: `Docs/Commercial_Multifamily_Residential_Program___Underwriting_Manual.pdf`, 11 pages, cover date "Dec 1, 2026" (author field on the cover reads "Someone" - a placeholder).
- Program: Lone Star Residual Property Association (LSRPA) Commercial Multifamily Residential Program. Single program, no ambiguity.
- Read from: **text layer** (`pdftotext -layout`), all 11 pages. No page needed image rendering; every page produced text. The page-image fallback was not exercised (`pdftoppm` is not installed), so formatting-only meaning (colour, strikethrough, highlight) could not be inspected. No formatting-based disposition was apparent in the extracted text; no legend exists.
- Page numbers are printed footer numbers; file page is the same.
- Tables read: eligible class-code table (p.3), limits table (p.4), deductible table (pp.4-5), premium payment plans (p.6).
- Unreadable content: none found. The extractor emitted non-UTF-8 dash characters in the title and a few labels; meaning was not affected.
- No amendment, addendum or override appears inside the document.

## 2. Constraint inventory

| ID | Class | Quote (short) | Page |
|---|---|---|---|
| LSRPA-HC-INS-001 | Hard | "not currently insured by an authorized insurer" | 1 |
| LSRPA-HC-DECL-001 | Hard | "At least three insurance companies, not in the same holding company group" | 1, 5 |
| LSRPA-HC-OFFER-001 | Hard | "has not received a valid offer of comparable coverage" | 1 |
| LSRPA-HC-TAX-001 | Hard | "no outstanding taxes, assessments, penalties or charges" | 2 |
| LSRPA-HC-VIOL-001 | Hard | "has not received written notice from a public authority" | 2 |
| LSRPA-HC-OCC-001 | Hard | "at least 75% occupied" | 2, 10 |
| LSRPA-HC-REPAIR-001 | Hard | "not under repair, renovation or construction" | 2 |
| LSRPA-HC-TYPE-001 | Hard | "apartment complexes, townhome rental communities and residential rental buildings of five or more units" | 2 |
| LSRPA-HC-CLASS-001 | Hard | "the eligible codes are below" | 2-3 |
| LSRPA-HC-COND-001 | Hard | "condemned or scheduled for demolition ... uninsurable" | 10 |
| LSRPA-HC-COV-001 | Hard | "Minimum coverage amount: 90% of actual cash value" | 9 |
| LSRPA-HC-INSP-001 | Hard | "must allow inspection of the property" | 5 |
| LSRPA-SC-DOCS-001 | Soft | Submission Requirements for Quote list | 5 |
| LSRPA-RF-ROOF-001, POOL, SPRK, EXTG, PLAY, SECU, STRS, DISR, LIAB, MISR, LIFE | Referral | "may not be acceptable"; "must be ..."; "may lead to underwriting action" | 9-10 |

Reviewed, not a constraint (administrative, pricing, binding, cancellation, renewal or process):

- Intro and General Rules: tying sales to other policies, forms and endorsements, Plan of Operation precedence (pp.1).
- "Agents must establish eligibility ... keep and submit on request written documentation of items 1 to 3" (p.2): a process duty on the agent. Not tested.
- Coverage forms and endorsements list (pp.3-4).
- Limits of Liability: property up to $5,000,000 per building and $15,000,000 per location, GL $1,000,000 / $2,000,000 (p.4). Describes coverage offered; no eligibility consequence is stated. Not tested.
- Deductibles and the 60-day change rule (pp.4-5, 9): out of scope by rule.
- Binding of coverage: no agent binding authority, premium before binding, electronic payment, hurricane suspension (pp.5-6). Process.
- Policy fee, premium payment, manual premium revision (pp.6-7): pricing, out of scope.
- Transfer or assignment, policy period, renewal declination test (two declinations), cancellation, refusal to renew (pp.7-9): renewal and policy-life provisions; the submission is new business.
- Requirements for Continuation: "No change in deductibles during the policy term unless the deductible is increased" (p.9): deductible, out of scope.
- Underwriting Reports (p.10), Conflict With Laws, Right to Appeal (p.11): process.

## 3. Judgement calls and unresolved source issues

Classification judgements:

1. **HC-CLASS-001 as hard.** The manual says CSP codes are "for statistical reporting". Treated as hard because the codes are presented as "the eligible codes". Alternative: soft. Flagged for review.
2. **HC-TYPE-001 five-unit minimum.** Applied to residential rental buildings only; the sentence is ambiguous about whether it also governs apartment complexes and townhome communities. The "up to 10 units" class codes suggest small apartment complexes are expected. The common-ownership clause is applied as a FAIL only when the submission states the buildings are not under common ownership.
3. **HC-VIOL-001 hard vs RF.** p.2 item 3 is mandatory eligibility wording (hard). pp.9-10 list "property code violations" among discretionary conditions. The two dispositions conflict; for matching I kept the explicit eligibility rule hard and added no referral twin. The score metaprompt says that when a factor appears in both a decline and a referral section, referral governs for scoring (score-neutral). The score skill still scores this constraint's status (R-VIOL), so that is a deviation if the business reads the pp.9-10 mention as governing. Flag for review.
4. **HC-COV-001 as hard.** The 90% ACV rule sits under "Requirements for Continuation of Coverage" in a section described as "the minimum standards to qualify for or renew". Treated as applying to new business too, matching how the Texas FAIR Plan skill handled its equivalent rule.
5. **HC-COND-001 and HC-OCC-001 split.** p.10 combines "habitable and at least 75% occupied". Split so each facet has one owner.
6. **Liability Exposures "must" statements** (pool, sprinklers, extinguishers, playground, security, stairways) are mandatory in wording but give no consequence and no objective test. Treated as referral indicators, consistent with the Texas FAIR Plan skill.

Unresolved source issues (not made constraints):

- **Geographic eligibility.** The Introduction limits eligibility to "areas designated by the Commissioner of Insurance as underserved, within fifteen miles of the coastal windstorm coverage area". The designated areas and the coverage area are not listed or mapped, so the rule cannot be tested. Not a constraint.
- **Plan of Operation.** "Where this Manual and the LSRPA Plan of Operation differ, the Plan of Operation governs." The Plan was not supplied. Provisions here may be superseded by it.
- **"Authorized insurer", "valid", "comparable", "standard market carrier"** are undefined.
- **Occupancy basis.** "Property" is not defined as per building or per whole property; resolved by the property-level rule in HC-OCC-001 (judgement).
- **p.5 vs p.1 declinations.** p.1 requires three named companies from different holding company groups; p.5 says "three standard market carriers". Treated as the same requirement; the stricter p.1 test governs.

## 4. Determinism evidence

Branch partition per rule (PASS / FAIL / INDETERMINATE are mutually exclusive and exhaustive over: statement present, statement absent, value missing):

| Rule | Partition |
|---|---|
| INS, OFFER, VIOL, REPAIR, INSP, COND | affirmative statement of compliance -> PASS; affirmative statement of violation -> FAIL; no field -> INDETERMINATE |
| DECL | >=3 distinct groups -> PASS; stated none, or stated-complete list with <3 -> FAIL; otherwise INDETERMINATE |
| TAX | none or all covered by affidavit -> PASS; uncovered item -> FAIL; status or coverage missing -> INDETERMINATE |
| OCC | >=75 -> PASS; <75 -> FAIL; missing or scale unknown -> INDETERMINATE |
| COV | every building limit >= 90% ACV -> PASS; any below -> FAIL; missing and no shortfall -> INDETERMINATE |
| CLASS | all supplied codes listed -> PASS; any unlisted -> FAIL; none supplied -> INDETERMINATE |
| TYPE | listed type with no contradiction -> PASS; other type, <5-unit rental building, or denied common ownership -> FAIL; type missing -> INDETERMINATE |

Boundary tests:

| Rule | Below | At | Above |
|---|---|---|---|
| OCC (75%) | 74.9 -> FAIL | 75 -> PASS | 75.1 -> PASS |
| COV (90% ACV) | limit 89% of ACV -> FAIL | 90% -> PASS | 91% -> PASS |
| DECL (3 groups) | 2 groups, list complete -> FAIL; 2 groups, no completeness statement -> INDETERMINATE | 3 -> PASS | 4 -> PASS |
| TYPE (5 units, rental building) | 4 -> FAIL | 5 -> PASS | 6 -> PASS |
| DOCS photos (90 days) | 89 days -> PASS | 90 days -> PASS (inclusive of "within 90 days") | 91 days -> INDETERMINATE |

## 5. Adversarial tests (hand-traced against the authored skill; no runtime execution)

| # | Scenario | Result |
|---|---|---|
| 1 | All PASS | MATCH - Confirmed, Permitted |
| 2 | One hard FAIL (OCC = 60) | NOT MATCH, Not permitted, FailureExplanations populated |
| 3 | Soft constraint missing a document | DOCS INDETERMINATE, never FAIL; overall MATCH - Conditional |
| 4 | Required data missing (no tax status) | TAX INDETERMINATE; listed in MissingInformation |
| 5 | PASS plus INDETERMINATE | MATCH - Conditional |
| 6 | PASS plus FAIL | NOT MATCH; FAIL beats PASS |
| 7 | Multiple FAILs (OCC, TAX) | NOT MATCH; every FAIL listed in FailureExplanations |
| 8 | Affirmative violation, missing corroborating field (occupancy 60%, no rent roll) | OCC FAIL stands; missing rent roll does not cancel it |
| 9 | Placeholder values ("N/A" tax status, empty declinations list) | treated as missing -> INDETERMINATE |
| 10 | Conflicting evidence (occupancy_percent 80 vs rent roll 60, no precedence) | OCC INDETERMINATE, both fields named, ValidationIssues entry |
| 11 | Numeric boundaries | see section 4 |
| 12 | Referral indicator present (pool unfenced) | listed in ReferralIndicators; status and overall result unchanged |
| 13 | Conditional MATCH | COV INDETERMINATE -> MATCH - Conditional, qualification listed |
| 14 | Malformed evaluation (a constraint not evaluated) | Validation Required, Match false, scoring blocked |

Not run against a real model; these are hand-traces only.

## 6. Contract validation

- Output block keys: ProgramIdentifier, SubmissionIdentifier, OverallMatchStatus, ScoringEligibility, HardConstraintsResult{Match, HardConstraints[RuleName, RuleDescription, Status, Narrative, SourceReference]}, SoftConstraints[same five keys], FailureExplanations, MissingInformation, ConditionalQualifications, ReferralIndicators[RuleName, Narrative, SourceReference], ValidationIssues.
- All three examples carry the same key set (verified by reading; abbreviated arrays carry the same entry keys). All four fenced `json` blocks parse (scripted check).
- Enums used in examples (`MATCH - Confirmed`, `NOT MATCH`, `MATCH - Conditional`, `Permitted`, `Not permitted`, `PASS`, `FAIL`, `INDETERMINATE`) are all declared in the block.

## 7. Frontmatter limits (measured by script)

| Field | Measured | Limit |
|---|---|---|
| `name` | 46 chars | 64 |
| `description` (single line) | 767 chars | 1024 |

`name` equals the folder name, no consecutive hyphens.

## 8. Format validation

- `skills-ref validate`: **not run** (not installed). Format compliance is not claimed beyond the hand-verified items.
- Hand-verified: frontmatter fields limited to name, description, metadata; metadata values all strings, `version` quoted; name matches folder; 349 lines (under 500); no `references/` folder or supporting file and no links to other files; ASCII only (scripted); 12 hard + 1 soft + 11 referral IDs, each defined once.

## 9. Open items

- Submission schema not supplied: field names are proposed concept names.
- Output contract proposed, not platform-confirmed.
- Resolve judgement calls 1-6 in section 3 with the business owner.
- Obtain the LSRPA Plan of Operation and the designated-area map; geographic eligibility is untested until then.
- Confirm whether limits of liability above the stated maximums should be an eligibility constraint.
- Image-based verification of formatting was not possible (`pdftoppm` missing).

## 10. Final disposition

**PROVISIONAL.** Every provision was read and classified with traceable quotes, and the mechanical checks pass. Not PASS because `skills-ref` was not run, tests were hand-traced only, and several classifications (section 3) await business confirmation.
