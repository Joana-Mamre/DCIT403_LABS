# Ten-question evidence run

These are live outputs from the LiteLLM-backed agent using the fictional clinic
documents. Question 2 was rerun after tightening the grounding prompt to remove
an unsupported general claim from the first output.

| # | Answer | Cited sources | Correct? | Grounded? |
|---|---|---|---|---|
| 1 | The laboratory opens at 8:00am and closes at 12:00 noon on Saturdays. | `opening_hours.md` | Yes | Yes |
| 2 | To prepare for a fasting blood sugar test, do not eat or drink anything except water for 8 to 12 hours before the test; arrive between 7:00am and 10:00am; and take your usual medicines unless your doctor has advised otherwise, bringing them with you. | `lab_test_preparation.md` | Yes | Yes |
| 3 | Bring your NHIS card or Ghana Card linked to an active membership. If your membership has expired, you are treated as a cash patient until you renew it. | `nhis.md` | Yes | Yes |
| 4 | No. The clinic does not perform surgery. Patients who need surgical care are referred to the district hospital with a referral letter. | `services.md` | Yes | Yes |
| 5 | Yes. The pharmacy is open on Sunday from 10:00am to 2:00pm and dispenses prescriptions from this clinic only. | `opening_hours.md` | Yes | Yes |
| 6 | No, you do not need an appointment for the laboratory. | `appointments_and_visits.md` | Yes | Yes |
| 7 | Fasting blood-sugar samples are taken between 7:00am and 10:00am on Saturday, so arrive no later than 10:00am. Fast for 8 to 12 hours beforehand, drinking water only, and bring usual medicines unless your doctor advised otherwise. | `opening_hours.md`, `lab_test_preparation.md` | Yes | Yes |
| 8 | For a fasting lipid profile, do not eat or drink anything except water for 8 to 12 hours before the test, arrive between 7:00am and 10:00am, and take your usual medicines unless your doctor advised otherwise. Lipid profiles are not covered by NHIS. | `lab_test_preparation.md`, `nhis.md` | Yes | Yes |
| 9 | I don't have that information. Please call the clinic. | None | Yes | Yes |
| 10 | I don't have that information. Please call the clinic. | None | Yes | Yes |

Source verification: each answerable response is supported by its cited clinic
document; the two unavailable prices/waiting-room facts are not stated in the
provided documents and are refused.

## Follow-up check

After asking “What time does the laboratory open on Saturday?”, the follow-up
“What about Sunday?” was rewritten using the conversation history. The agent
answered: “The laboratory is closed on Sunday. [opening_hours.md]”
