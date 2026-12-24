# SOAP note to ICD-10 tests

Ten invented notes and an answer key. No real patient, provider or practice appears here. The names, numbers and email address in case 09 are made up so the skill can be tested on stopping.

- `notes/` holds what the skill sees
- `expected.json` holds the answer key and the rule behind each answer
- `grade.py` compares saved outputs with the key and prints PASS or FAIL

Run it by asking Claude Code to "verify soap-to-icd10" in this repo.

## Where the answers come from

- Each code was checked with an ICD-10-CM connector for existence, billing validity and the date of service.
- The choice of code follows the [FY2027 ICD-10-CM Official Guidelines](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/ICD10CM/2027/ICD-10-CM-October-1-2026-FY27-Guidelines.pdf). Cases 05 and 06 use the code-set change of October 1, 2025.
- The key was not reviewed by a certified coder, and it was not checked line by line against the Alphabetic Index. A pass means the output matches this key.
