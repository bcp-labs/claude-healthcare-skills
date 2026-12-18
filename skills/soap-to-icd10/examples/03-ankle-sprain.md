# Example 3: ankle sprain

All details below are invented. No real patient or provider.

This one tests laterality, the specific ligament and the 7th character on an injury code.

## Input

**Date of service:** 2026-11-16
**Setting:** Office visit, new problem

**S:** 27-year-old male rolled his right ankle playing basketball yesterday. Pain and swelling on the outside of the ankle. Able to walk with a limp.

**O:** Swelling over the lateral right ankle. Tenderness over the anterior talofibular ligament. No bony tenderness. Ottawa ankle rules negative, so no x-ray. Ankle is stable on exam.

**A:** Right ankle sprain, anterior talofibular ligament, grade 1.

**P:** Rest, ice, compression and elevation. Ankle brace. Follow up in 2 weeks if not improving.

## Output

> **Draft only. A clinician or certified coder confirms the final codes.**

**Date of service:** 2026-11-16 (office, outpatient)

| Order | Code | Description | Supported by | Validated |
|---|---|---|---|---|
| 1 | S93.491A | Sprain of other ligament of right ankle, initial encounter | "Right ankle sprain, anterior talofibular ligament" | Yes, as of 2026-11-16 |

**Why this code**
- Laterality is right, and the note names the ligament.
- The connector lists talofibular ligament sprains under "other ligament", so the code comes from that group. A coder should confirm this against the Alphabetic Index.
- `S93.491` alone is a category header and fails validation. The 7th character `A` is added because this is the first visit with active treatment.

**Not coded**
- External cause and activity codes (basketball): report them only if your payer or state requires them. Not looked up here.

**Questions for the provider**
- None.

**Validation log:** `validate_code` on `S93.491A` returned valid for HIPAA transactions and in effect on 2026-11-16. `validate_code` on `S93.491` returned a category header that is not valid for HIPAA transactions, which is why the 7th character was added.
