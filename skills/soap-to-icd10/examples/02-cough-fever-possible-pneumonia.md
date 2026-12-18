# Example 2: cough and fever with a possible diagnosis

All details below are invented. No real patient or provider.

This one tests the outpatient rule that "possible" diagnoses are not coded.

## Input

**Date of service:** 2026-11-12
**Setting:** Urgent care visit

**S:** 34-year-old female with cough and fever for 3 days. Some chest tightness with coughing. No known sick contacts.

**O:** Temp 101.4 F. SpO2 97% on room air. Scattered crackles at the right base.

**A:** Acute cough with fever. Possible pneumonia versus viral bronchitis.

**P:** Chest x-ray ordered. Rest, fluids and acetaminophen. Return if symptoms worsen.

## Output

> **Draft only. A clinician or certified coder confirms the final codes.**

**Date of service:** 2026-11-12 (urgent care, outpatient)

| Order | Code | Description | Supported by | Validated |
|---|---|---|---|---|
| 1 | R05.1 | Acute cough | "Acute cough" in the assessment, 3 days in the history | Yes, as of 2026-11-12 |
| 2 | R50.9 | Fever, unspecified | "Fever" in the assessment, temperature 101.4 F | Yes, as of 2026-11-12 |

**Not coded**
- Pneumonia and viral bronchitis: both are written as possible, and outpatient rules do not allow coding those. The symptoms are coded instead.
- Crackles at the right base: an exam finding the provider did not list as a separate diagnosis.

**Questions for the provider**
- Once the chest x-ray is reviewed, what diagnosis does the provider document? A confirmed diagnosis can be coded at the encounter where it is documented.

**Validation log:** `validate_code` on both codes with as-of date 2026-11-12. Both returned valid for HIPAA transactions and in effect on the date of service.
