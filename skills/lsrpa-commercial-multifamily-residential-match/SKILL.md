---
name: lsrpa-commercial-multifamily-residential-match
description: Evaluates a commercial multifamily submission against the Lone Star Residual Property Association (LSRPA) Commercial Multifamily Residential Program (Underwriting Manual, Dec 1, 2026) hard constraints, soft constraint and referral indicators, and returns a JSON result of MATCH - Confirmed, MATCH - Conditional, NOT MATCH or Validation Required with constraint-level findings. Use when deciding whether an apartment complex, townhome rental community or residential rental building submission is eligible for the LSRPA program, or when the user mentions LSRPA, Lone Star Residual Property Association, declinations or program eligibility. Does not compute a score; the companion skill lsrpa-commercial-multifamily-residential-score does that for eligible submissions.
metadata:
  display_name: "LSRPA Commercial Multifamily Residential Program - Match"
  program: "Lone Star Residual Property Association Commercial Multifamily Residential Program"
  source: "Commercial_Multifamily_Residential_Program___Underwriting_Manual.pdf, Underwriting Manual, 2026-12-01"
  version: "0.1"
---
#Testing
# LSRPA Commercial Multifamily Residential Program - Match Skill


## How to use this skill

1. Read the submission. Apply only the rules in this file. Do not use general insurance knowledge, other programs' rules or market convention.
2. Evaluate every hard and soft constraint below **independently**. One result never decides another.
3. Check each referral indicator against the submission. Indicators have no status and never change the Match result.
4. Combine results with the overall decision table and return the output format below.
5. Never calculate, estimate or mention a score, points, weights or bands. Scoring belongs to a separate Score skill.
6. Never treat deductible, SIR or premium (rate, pricing, policy fee, payment plan) as an eligibility factor.

Submission field names below are **proposed concept names**. Map each to the real field whose content answers the question. Do not rely on a name alone. Percentage fields may be scaled 0-1 or 0-100: confirm the scale before comparing against a threshold, and if it cannot be established the constraint is INDETERMINATE.

Page numbers are the **printed** footer numbers of the manual ("Page n of 11"). The PDF file page is the same number.

## Statuses

| Status | Meaning |
|---|---|
| PASS | Supplied evidence satisfies the constraint |
| FAIL | Supplied evidence affirmatively violates a **hard** constraint. Only hard constraints can FAIL |
| INDETERMINATE | Required information is missing or cannot be established. Never use it for doubt about how to read a rule |

- Blank, null or not supplied means missing information.
- A placeholder or default ("N/A", "TBD", "unknown", "0", an empty list) is not evidence unless the schema defines its meaning. Treat it as missing.
- A missing corroborating field never cancels a FAIL that another populated field establishes.
- **Conflicting evidence:** if two populated fields of equal authority conflict and no field is named as governing, do not choose. The constraint is INDETERMINATE, the Narrative names both fields, and the conflict is added to `ValidationIssues`. Never FAIL on a disputed value.
- **Multiple buildings:** where a rule says "any building", one affirmative violation is enough for FAIL.
- Soft constraints are PASS or INDETERMINATE only.

## Overall decision

| Constraint results | `OverallMatchStatus` | `Match` | `ScoringEligibility` |
|---|---|---|---|
| Every applicable constraint PASS | MATCH - Confirmed | true | Permitted |
| At least one INDETERMINATE, no FAIL | MATCH - Conditional | true | Permitted |
| At least one hard FAIL | NOT MATCH | false | Not permitted |
| Evaluation missing, malformed or incomplete (a constraint not evaluated, submission unreadable) | Validation Required | false | Blocked pending validation |

- FAIL beats PASS and INDETERMINATE.
- A conditional result lists **every** INDETERMINATE constraint and the information needed to resolve it, in `MissingInformation` and `ConditionalQualifications`.
- Never report a conditional result as confirmed.

## Hard constraints

### LSRPA-HC-INS-001 - Not currently insured by an authorized insurer
- **Source:** p.1, Program Eligibility Requirements. "Property owners are eligible for commercial multiperil coverage if they are not currently insured by an authorized insurer and all of the following apply:"
- **Fields:** `currently_insured_by_authorized_insurer` (governing); current-policy record (corroborating)
- **PASS:** states not currently insured by an authorized insurer
- **FAIL:** states currently insured by an authorized insurer, or a populated current-policy record shows an authorized insurer's term covering the proposed effective date
- **INDETERMINATE:** no field answers it
- **Note:** a cancelled, lapsed or non-renewed policy is not "currently insured". The manual does not define "authorized insurer"; do not narrow it.

### LSRPA-HC-DECL-001 - Three declinations from different holding company groups
- **Source:** p.1, item 1. "At least three insurance companies, not in the same holding company group, licensed to write and actually writing commercial property insurance in Texas have declined to provide coverage (the three companies must be named)". p.5: "Declinations of coverage from three standard market carriers (a cancellation or nonrenewal by an authorized insurer counts as a declination)"
- **Fields:** `declinations[]` with carrier name, holding company group, type, date (governing); `declinations_obtained`; `declination_list_complete`
- **PASS:** at least three named entries with different holding company groups. Cancellation or non-renewal by an authorized insurer counts as an entry. Exactly three distinct groups is PASS
- **FAIL:** the submission states no declinations were obtained or sought, or states its list is complete and it holds fewer than three distinct holding company groups
- **INDETERMINATE:** entries are missing, unnamed or holding company group unknown, and no completeness statement exists
- **Note:** count distinct holding company groups, not entries. Carrier licensing is not tested unless the submission carries a field for it. The two-declination test on p.7 applies to renewals only and is not tested here.

### LSRPA-HC-OFFER-001 - No valid comparable offer
- **Source:** p.1, item 1. "the applicant has not received a valid offer of comparable coverage from a licensed insurer, excluding surplus lines insurers"
- **Fields:** `valid_offer_received` (governing); `offers[]` with insurer and licensing type
- **PASS:** states no valid comparable offer, or lists only surplus lines offers
- **FAIL:** states a valid comparable offer from a licensed, non-surplus-lines insurer
- **INDETERMINATE:** no field answers it
- **Note:** "comparable" and "valid" are undefined. Use the submission's own statement; do not judge comparability.

### LSRPA-HC-TAX-001 - No outstanding taxes or charges
- **Source:** p.2, item 2. "There are no outstanding taxes, assessments, penalties or charges on the property, except those covered by a properly filed deferral affidavit."
- **Fields:** `outstanding_taxes_or_charges` (governing); `deferral_affidavit_filed` (exception)
- **PASS:** none outstanding, or every outstanding item is covered by a properly filed deferral affidavit
- **FAIL:** an outstanding item is stated and no deferral affidavit covers it (any building)
- **INDETERMINATE:** tax status not supplied, or an item is stated and affidavit coverage is not supplied

### LSRPA-HC-VIOL-001 - No written notice of code violation
- **Source:** p.2, item 3. "The applicant has not received written notice from a public authority that the property violates any building, housing, sanitation, health, fire or safety code, ordinance or rule."
- **Fields:** `public_authority_violation_notice` (governing)
- **PASS:** states no such notice
- **FAIL:** states such a notice was received
- **INDETERMINATE:** not supplied
- **Note:** the manual gives no cure exception. If a notice is stated as resolved, do not PASS and do not create an exception. Add a `ValidationIssues` entry for human review. The discretionary mention of "property code violations" on pp.9-10 does not widen this test.

### LSRPA-HC-OCC-001 - At least 75% occupied
- **Source:** p.2, item 4. "The property is at least 75% occupied." p.10, Condition of the Structure: "The property must be habitable and at least 75% occupied."
- **Fields:** `occupancy_percent` for the property (governing); occupied and total unit counts, rent roll occupancy by building (corroborating)
- **PASS:** property-level occupancy is greater than or equal to 75%. Exactly 75% is PASS
- **FAIL:** property-level occupancy is below 75%
- **INDETERMINATE:** no occupancy figure, or the percentage scale cannot be established
- **Note:** use the property-level figure if supplied; otherwise occupied units divided by total units across all buildings. Per-building figures alone do not establish the property-level figure: FAIL only if every building is below 75%, otherwise INDETERMINATE. Do not invent a cure period.

### LSRPA-HC-REPAIR-001 - Not under repair, renovation or construction
- **Source:** p.2, item 5. "The property is not under repair, renovation or construction."
- **Fields:** `under_repair_or_renovation` (governing); `construction_status`, `renovation_details` (corroborating)
- **PASS:** states not under repair, renovation or construction
- **FAIL:** states under repair, renovation or construction (any building)
- **INDETERMINATE:** not supplied
- **Note:** no size or cost threshold is stated; do not add one.

### LSRPA-HC-TYPE-001 - Eligible risk type
- **Source:** p.2, Eligible Commercial Risks. "Eligible risks are apartment complexes, townhome rental communities and residential rental buildings of five or more units under common ownership."
- **Fields:** `risk_type` or occupancy description (governing); `total_unit_count`, `common_ownership` (supporting)
- **PASS:** risk type is an apartment complex, townhome rental community or residential rental building, with no contradicting unit or ownership statement
- **FAIL:** populated risk type is something else; or the risk is a residential rental building and the stated total unit count is below five; or the submission states the buildings are not under common ownership
- **INDETERMINATE:** risk type not supplied
- **Note:** the five-unit minimum is applied to residential rental buildings only, because the sentence is ambiguous on whether it also governs the other two types. This is a reviewed judgement; do not extend it. The unit-range class codes (for example "up to 10 units") imply apartment complexes may be small, which supports this reading.

### LSRPA-HC-CLASS-001 - Eligible CSP class code
- **Source:** p.3, Eligible Commercial Risks table. "LSRPA uses ISO CSP classification codes for statistical reporting; the eligible codes are below." (p.2)
- **Eligible property codes:** 0311, 0312, 0313, 0321, 0322, 0323. **Eligible general liability codes:** 60010, 60011
- **Fields:** `property_class_code`, `gl_class_code` (governing)
- **PASS:** every supplied code is in its list
- **FAIL:** a supplied code is not in its list
- **INDETERMINATE:** no class code supplied
- **Note:** the manual says the codes are for "statistical reporting", so treating a non-listed code as FAIL is a reviewed judgement. Do not cross-check unit ranges or mercantile status unless the submission's own unit count affirmatively contradicts the code; then add a `ValidationIssues` entry.

### LSRPA-HC-COND-001 - Habitable; not condemned or scheduled for demolition
- **Source:** p.10, Condition of the Structure. "Buildings that are condemned or scheduled for demolition, for any reason, are uninsurable."
- **Fields:** `condemned_status`, `scheduled_for_demolition` (governing); `habitability` (corroborating)
- **PASS:** states not condemned and not scheduled for demolition
- **FAIL:** states condemned or scheduled for demolition, or `habitability` states uninhabitable (any building)
- **INDETERMINATE:** neither status field and no habitability statement supplied
- **Note:** the 75% occupancy test in the same section is owned by `LSRPA-HC-OCC-001`.

### LSRPA-HC-COV-001 - Coverage at least 90% of actual cash value
- **Source:** p.9, Requirements for Continuation of Coverage. "Minimum coverage amount: 90% of actual cash value." The Underwriting Rules introduction says the section "sets the minimum standards to qualify for or renew an LSRPA policy."
- **Fields:** `requested_building_limit`, `actual_cash_value` per building (governing)
- **PASS:** for every building, requested limit is greater than or equal to 90% of actual cash value. Exactly 90% is PASS
- **FAIL:** for any building, requested limit is less than 90% of actual cash value
- **INDETERMINATE:** limit or actual cash value is missing for a building and no building shows a shortfall
- **Note:** replacement cost is not actual cash value; do not substitute it. This tests the amount of coverage requested, not any limit of liability, deductible or premium.

### LSRPA-HC-INSP-001 - Agrees to property inspection
- **Source:** p.5, Binding of Coverage. "The policyholder must allow inspection of the property at the Association's request."
- **Fields:** `inspection_consent` (governing)
- **PASS:** consent given
- **FAIL:** consent refused
- **INDETERMINATE:** not supplied

## Soft constraint

### LSRPA-SC-DOCS-001 - Required quote documents supplied
- **Source:** p.5, Submission Requirements for Quote: "Declinations of coverage from three standard market carriers"; "Current rent roll showing occupancy by building"; "Statement of values for all buildings and structures"; "Replacement cost valuation for each building/structure (MSB or another acceptable valuation tool)"; "Loss runs for the last 3 years"; "Photos of each building's exterior and roof, dated within 90 days"
- **Fields:** `documents_provided[]` or a presence flag per item (governing); photo dates (for the 90-day test)
- **PASS:** every item supplied, and photo dates, where supplied, are within 90 days
- **INDETERMINATE:** one or more items not supplied, or photos are shown to be dated more than 90 days before the submission date. List each in `MissingInformation`
- **Note:** this checks document presence only. The substance of the declinations is judged by `LSRPA-HC-DECL-001`; do not let one result decide the other.

## Referral indicators

These are discretionary or give no testable standard. They have no status. When the submission affirmatively shows the condition, add an entry to `ReferralIndicators`. When information is absent, add nothing. They never cause FAIL or INDETERMINATE.

| ID | Indicator | Source and quote |
|---|---|---|
| LSRPA-RF-ROOF-001 | Roof with existing damage or deterioration, or older than 20 years | p.10, Roofing. "roofs with existing damage or deterioration, or older than 20 years, may not be acceptable." |
| LSRPA-RF-POOL-001 | Pool not fenced, or gates not self-closing and self-latching | p.10, Liability Exposures. "Pools must be fenced with self-closing, self-latching gates." |
| LSRPA-RF-SPRK-001 | Fire sprinkler system not maintained, working or inspected annually | p.10. "Fire sprinkler systems must be maintained, working and inspected annually." |
| LSRPA-RF-EXTG-001 | Fire extinguishers not accessible in common areas and on each floor | p.10. "Fire extinguishers must be accessible in common areas and on each floor." |
| LSRPA-RF-PLAY-001 | Playground or fitness equipment not properly maintained | p.10. "Playground and fitness equipment must be properly maintained." |
| LSRPA-RF-SECU-001 | Common areas not secured to residents and their guests | p.10. "Common areas must be secured so only residents and their guests have access." |
| LSRPA-RF-STRS-001 | Exterior stairways, balconies or walkways not in good repair or railings not secure | p.10. "Exterior stairways, balconies and walkways must be in good repair with secure railings." |
| LSRPA-RF-DISR-001 | Property in disrepair or with existing damage | p.9. "property in disrepair or with existing damage" |
| LSRPA-RF-LIAB-001 | Excessive or unusual liability exposure | p.9. "excessive or unusual liability exposure, including unfenced or unsecured pools" |
| LSRPA-RF-MISR-001 | Material misrepresentation indicated | p.9. "material misrepresentation" |
| LSRPA-RF-LIFE-001 | Life-safety issue, including inoperable smoke detectors | p.10. "life-safety issues, including inoperable smoke detectors" |

The p.9 items are introduced as "These conditions may lead to underwriting action, from restricted coverage up to cancellation or nonrenewal". The wording is discretionary and the manual gives no objective test. Condemned property is a hard constraint through `LSRPA-HC-COND-001`; it is not repeated here.

## Output format

Return a single JSON object with exactly these keys. Use empty arrays, not omitted keys. This contract is proposed, not platform-confirmed. `HardConstraintsResult` is the shape the Score skill consumes: when `Match` is true every `Status` is `PASS` or `INDETERMINATE`, and `FAIL` appears only when `Match` is false. List every hard constraint exactly once.

```json
{
  "ProgramIdentifier": "<program id>",
  "SubmissionIdentifier": "<id or null>",
  "OverallMatchStatus": "MATCH - Confirmed | MATCH - Conditional | NOT MATCH | Validation Required",
  "ScoringEligibility": "Permitted | Not permitted | Blocked pending validation",
  "HardConstraintsResult": {
    "Match": true,
    "HardConstraints": [
      {
        "RuleName": "<PREFIX>-HC-<TOKEN>-001",
        "RuleDescription": "<what the constraint requires>",
        "Status": "PASS | FAIL | INDETERMINATE",
        "Narrative": "<field values used and the reasoning>",
        "SourceReference": "<page, section, short verbatim quote>"
      }
    ]
  },
  "SoftConstraints": [
    {
      "RuleName": "<PREFIX>-SC-<TOKEN>-001",
      "RuleDescription": "<what the constraint requires>",
      "Status": "PASS | INDETERMINATE",
      "Narrative": "<field values used and the reasoning>",
      "SourceReference": "<page, section, short verbatim quote>"
    }
  ],
  "FailureExplanations": ["<constraint id: reason>"],
  "MissingInformation": ["<constraint id: field or document needed>"],
  "ConditionalQualifications": ["<constraint id: what remains unconfirmed>"],
  "ReferralIndicators": [
    {
      "RuleName": "<PREFIX>-RF-<TOKEN>-001",
      "Narrative": "<evidence from the submission>",
      "SourceReference": "<page, section, short verbatim quote>"
    }
  ],
  "ValidationIssues": ["<issue>"]
}
```

## Examples

All values are synthetic. In each example the constraint arrays are abbreviated to the entries that matter; a real result lists every hard constraint and the soft constraint.

**Confirmed**

```json
{
  "ProgramIdentifier": "LSRPA-CMR",
  "SubmissionIdentifier": "SYN-001",
  "OverallMatchStatus": "MATCH - Confirmed",
  "ScoringEligibility": "Permitted",
  "HardConstraintsResult": {
    "Match": true,
    "HardConstraints": [
      {
        "RuleName": "LSRPA-HC-OCC-001",
        "RuleDescription": "Property must be at least 75% occupied",
        "Status": "PASS",
        "Narrative": "occupancy_percent = 92 (0-100 scale). At or above 75%.",
        "SourceReference": "p.2, Program Eligibility Requirements item 4: 'The property is at least 75% occupied.'"
      }
    ]
  },
  "SoftConstraints": [
    {
      "RuleName": "LSRPA-SC-DOCS-001",
      "RuleDescription": "Required quote documents must be supplied",
      "Status": "PASS",
      "Narrative": "All six required items are present in documents_provided; photos dated within 90 days.",
      "SourceReference": "p.5, Submission Requirements for Quote"
    }
  ],
  "FailureExplanations": [],
  "MissingInformation": [],
  "ConditionalQualifications": [],
  "ReferralIndicators": [],
  "ValidationIssues": []
}
```

**Not match** (one affirmative FAIL; the missing document does not hide it)

```json
{
  "ProgramIdentifier": "LSRPA-CMR",
  "SubmissionIdentifier": "SYN-002",
  "OverallMatchStatus": "NOT MATCH",
  "ScoringEligibility": "Not permitted",
  "HardConstraintsResult": {
    "Match": false,
    "HardConstraints": [
      {
        "RuleName": "LSRPA-HC-OCC-001",
        "RuleDescription": "Property must be at least 75% occupied",
        "Status": "FAIL",
        "Narrative": "occupancy_percent = 60 (0-100 scale). Below 75%.",
        "SourceReference": "p.2, Program Eligibility Requirements item 4: 'The property is at least 75% occupied.'"
      }
    ]
  },
  "SoftConstraints": [
    {
      "RuleName": "LSRPA-SC-DOCS-001",
      "RuleDescription": "Required quote documents must be supplied",
      "Status": "INDETERMINATE",
      "Narrative": "Loss runs for the last 3 years not supplied.",
      "SourceReference": "p.5, Submission Requirements for Quote: 'Loss runs for the last 3 years'"
    }
  ],
  "FailureExplanations": ["LSRPA-HC-OCC-001: occupancy_percent is 60, below 75"],
  "MissingInformation": ["LSRPA-SC-DOCS-001: loss runs for the last 3 years"],
  "ConditionalQualifications": [],
  "ReferralIndicators": [],
  "ValidationIssues": []
}
```

**Conditional** (no FAIL, one INDETERMINATE, one referral indicator that does not change the result)

```json
{
  "ProgramIdentifier": "LSRPA-CMR",
  "SubmissionIdentifier": "SYN-003",
  "OverallMatchStatus": "MATCH - Conditional",
  "ScoringEligibility": "Permitted",
  "HardConstraintsResult": {
    "Match": true,
    "HardConstraints": [
      {
        "RuleName": "LSRPA-HC-COV-001",
        "RuleDescription": "Coverage amount must be at least 90% of actual cash value",
        "Status": "INDETERMINATE",
        "Narrative": "requested_building_limit supplied; actual_cash_value not supplied for building 1.",
        "SourceReference": "p.9, Requirements for Continuation of Coverage: 'Minimum coverage amount: 90% of actual cash value.'"
      }
    ]
  },
  "SoftConstraints": [],
  "FailureExplanations": [],
  "MissingInformation": ["LSRPA-HC-COV-001: actual cash value for building 1"],
  "ConditionalQualifications": ["LSRPA-HC-COV-001: coverage of at least 90% of actual cash value is unconfirmed"],
  "ReferralIndicators": [
    {
      "RuleName": "LSRPA-RF-POOL-001",
      "Narrative": "pool_fenced = false.",
      "SourceReference": "p.10, Liability Exposures: 'Pools must be fenced with self-closing, self-latching gates.'"
    }
  ],
  "ValidationIssues": []
}
```

## Grounding pass

Before returning, check each item and fix anything that fails.

- [ ] Every hard constraint appears once in `HardConstraints`, and the soft constraint appears in `SoftConstraints`.
- [ ] Every FAIL is a hard constraint resting on a populated field that affirmatively violates it.
- [ ] Every INDETERMINATE names the missing field or document, or the two conflicting fields.
- [ ] No placeholder or default was treated as evidence.
- [ ] Referral indicators have no status and did not change the overall result.
- [ ] `Match` is true only for Confirmed and Conditional, and `FAIL` appears only when `Match` is false.
- [ ] No score, points, weight or band appears in the output, and no deductible, SIR or premium was used.
- [ ] Output keys match the format exactly.
