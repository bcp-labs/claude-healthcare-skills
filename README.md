# Claude healthcare skills

Small, practical Claude skills for healthcare work, built only on public standards and public data. Each skill drafts. A clinician, coder or other qualified person confirms the final answer.

## Skills

| Skill | What it does | Status |
|---|---|---|
| [SOAP note to ICD-10](skills/soap-to-icd10) | Drafts and validates ICD-10-CM diagnosis codes from an outpatient SOAP note | Ready |

More skills are on the way. This list will grow as each one is built and tested.

## Checking the work

Skills with test cases can be re-checked any time with the [verify skill](.claude/skills/verify/SKILL.md). SOAP note to ICD-10 is covered first.

## Ground rules

- Public data and public standards only.
- Demos use invented people and invented providers. No real patient data.
- Anything that suggests codes or clinical content is a draft, and each skill's README says so.
- Every code is validated against a live source. If the source cannot answer, the skill says so instead of guessing.

## Security

These skills run inside Claude and call public-data connectors. They need no API keys, tokens or secrets, and nothing in this repo should ever contain any. See each skill's README for what it touches and what it never stores.

## License

MIT. See [LICENSE](LICENSE).
