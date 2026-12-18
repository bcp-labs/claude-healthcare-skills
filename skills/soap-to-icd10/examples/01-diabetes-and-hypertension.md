# Example 1: diabetes and hypertension follow-up

All details below are invented. No real patient or provider.

## Input

**Date of service:** 2026-11-10
**Setting:** Office visit, established patient

**S:** 58-year-old male here for follow-up of diabetes and blood pressure. Reports increased thirst and frequent urination for 2 weeks. Takes metformin daily and missed some doses last month. No chest pain.

**O:** BP 134/84. Weight 212 lb. Fingerstick glucose 286. A1c today 9.2%.

**A:**
1. Type 2 diabetes mellitus with hyperglycemia.
2. Essential hypertension, stable.

**P:** Increase metformin dose. Repeat A1c in 3 months. Continue current blood pressure medication. Diet counseling.

## Output

> **Draft only. A clinician or certified coder confirms the final codes.**

**Date of service:** 2026-11-10 (office, outpatient)

| Order | Code | Description | Supported by | Validated |
|---|---|---|---|---|
| 1 | E11.65 | Type 2 diabetes mellitus with hyperglycemia | Assessment item 1 | Yes, as of 2026-11-10 |
| 2 | I10 | Essential (primary) hypertension | Assessment item 2 | Yes, as of 2026-11-10 |
| 3 | Z79.84 | Long term (current) use of oral hypoglycemic drugs | Takes metformin daily | Yes, as of 2026-11-10 |

**Not coded**
- Increased thirst and frequent urination: routine symptoms of the coded hyperglycemia.
- A1c and glucose values: the provider already documented the diagnosis, so the lab values are support only.
- Missed metformin doses: a coder may decide whether a medication noncompliance status code applies. No code suggested here.

**Questions for the provider**
- Were any diabetes-related conditions evaluated at this visit (kidney, eye, nerve or circulation)? None are documented, so none are coded.

**Validation log:** `validate_code` on all three codes with as-of date 2026-11-10. All returned valid for HIPAA transactions and in effect on the date of service.
