# Wednesday session notes

- Never store diagnoses or test results: health information is sensitive personal data under Ghana's Data Protection Act, 2012 (Act 843), and is not needed to answer clinic FAQ questions.
- Never store NHIS membership/card numbers: persistent identifiers create unnecessary privacy and security risk; Act 843's data-protection principles call for purpose limitation and data minimisation.
- Never store passwords, payment credentials, or other authentication secrets: they are unnecessary for this assistant and must be protected from unauthorised access under Act 843's security safeguards.

## Scenario data inventory and access plan

This is the team's proposed inventory for Template 4; the problem owner and TA
must review and approve it before any non-fictional clinic data is used.

| Data the owner may share | Form and preparation | Storage and access |
|---|---|---|
| Approved opening hours, services, NHIS rules, test-preparation instructions, and visit guidance | Owner-provided Markdown or plain-text FAQ/policy documents. Share general clinic information only; exclude patient-level records. Check the content with the owner before use. | Keep approved source documents in `docs/` in the team's access-controlled project workspace. |
| Retrieval index derived from those documents | Chroma embeddings and text chunks generated locally from the approved source documents. | Keep the database in the local `db/` directory, which is Git-ignored. Restrict access to the project team; rebuild it from approved documents if needed. |
| Optional user presentation preference | One non-sensitive preference, such as preferred language, associated only with a local demo user key. Do not put health or membership data here. | Keep in `memory.json` in the local project workspace. Do not share or commit real user preferences. |

Before sharing any real documents, the owner must remove names, contact details,
NHIS/member identifiers, diagnoses, test results, and other personal data.
Use fictional or aggregated examples where possible; do not assume that merely
removing a name makes a patient record anonymous. Do not send real personal or
health data to an external model provider without the owner's explicit approval
and an appropriate privacy/security review. Limit project access to named team
members, use approved storage, and remove working copies when the project ends.
