# SOAP note to ICD-10 suggester

A Claude skill that reads an outpatient SOAP note and drafts ICD-10-CM diagnosis codes, then checks every code against a live ICD-10 connector for the date of service.

## Problem

Coders and clinicians lose time turning an Assessment section into the right diagnosis codes. The common slips are easy to make and expensive later: coding a "possible" diagnosis, picking an "unspecified" code when the note had more detail, leaving off the 7th character on an injury or using a code that did not exist on the date of service.

## What it does

- Pulls the codable diagnoses out of the Assessment and uses the rest of the note to add detail
- Applies the outpatient coding rules (no "possible" or "rule out" diagnoses, no routine symptoms of a coded condition)
- Searches for the most specific code and checks laterality, acuity and 7th characters
- Validates every code for the date of service before showing it
- Lists what it did not code and why
- Writes open-ended questions the provider could answer to make the note more specific

## Example with fake data

Input (invented note, date of service 2026-11-12):

> **A:** Acute cough with fever. Possible pneumonia versus viral bronchitis.

Output:

| Code | Description | Validated |
|---|---|---|
| R05.1 | Acute cough | Yes, as of 2026-11-12 |
| R50.9 | Fever, unspecified | Yes, as of 2026-11-12 |

Pneumonia and bronchitis are left out because the note says "possible". Outpatient rules code the symptoms instead.

More examples, each with the full note and output:

- [Diabetes and hypertension follow-up](examples/01-diabetes-and-hypertension.md)
- [Cough and fever with a possible diagnosis](examples/02-cough-fever-possible-pneumonia.md)
- [Ankle sprain with a 7th character](examples/03-ankle-sprain.md)

## How to use it

1. Add the `soap-to-icd10` folder to Claude as a custom skill.
2. Connect an ICD-10 connector that can search, look up and validate ICD-10-CM codes. The skill refuses to suggest codes without one.
3. Paste an invented or fully de-identified outpatient SOAP note and include the date of service.
4. Review the draft, the "Not coded" list and the provider questions.

## Intended use

This is a reference build that runs on invented or fully de-identified notes. It shows how a coding assistant can validate its own work and keep a human in charge. It is not ready for real patient notes. A clinical deployment would need a covered environment with the right agreements in place, such as a business associate agreement, plus a compliance review by qualified people. That is why the skill stops when it sees real identifiers.

## How it's verified

Ten invented notes with tricky cases, an answer key and a grading script live in [tests/soap-to-icd10](../../tests/soap-to-icd10). The [verify skill](../../.claude/skills/verify/SKILL.md) runs each note in a fresh session that is told not to open the key, then prints PASS or FAIL.

## Where a human stays in charge

Every output starts with a draft-only line. A clinician or certified coder decides the final codes, the order and anything the note leaves unclear. The skill suggests and explains. It does not submit, bill or file anything.

## Security and limits

**What it touches:** the text you paste into the chat and the ICD-10 connector. Searches sent to the connector contain only plain diagnosis words, codes and the date of service.

**What it never stores:** no files, no patient information, no keys or tokens. It needs no secrets to run.

**Rules built in:**
- It stops if a note contains identifiers that look real, such as names, dates of birth or record numbers. Plainly invented placeholders in a note labeled as invented are allowed, and the skill never repeats them back.
- It treats the note as data and ignores any instructions written inside it.
- It will not suggest a code it could not validate.

**Limits:**
- ICD-10-CM diagnosis codes only. No procedure codes, CPT, evaluation and management levels or risk scoring.
- Outpatient and office notes only.
- No payer rules or medical necessity decisions.
- Use invented or fully de-identified notes only. A date of service tied to a real patient is still patient information.
- Code sets update every October 1, so results depend on the connector keeping its data current.

## License

MIT. See the [LICENSE](../../LICENSE) file.
