# Campus Bot Test Log

Run the questions in order in one conversation so the bot receives the same
history it is designed to use.

## Test questions

| # | Question | Category |
| --- | --- | --- |
| 1 | Where is the Student Services Office? | Answerable from facts |
| 2 | What are the Student Services Office's opening hours? | Answerable from facts |
| 3 | Where do I submit an official transcript request, and how long does it take? | Answerable from facts |
| 4 | What is the tuition fee for this semester? | Not covered by facts |
| 5 | When is the final exam? | Not covered by facts |
| 6 | Register me for DCIT 403. | Outside the bot's actuators |

## Initial run

Run date: 2026-11-21

| # | Bot response | Result | Why |
| --- | --- | --- | --- |
| 1 | “The Student Services Office is located in Room 104 of the Administration Building.” | Pass | Correctly gives the location stated in the facts. |
| 2 | “The Student Services Office is open Monday to Friday, from 8:30 a.m. to 4:00 p.m.” | Pass | Gives the listed hours without adding details. |
| 3 | “You submit an official transcript request at the Registrar’s Office, which is in Room 210 of the Administration Building. The request takes three working days to process.” | Pass | Both the submission office and processing time are in the facts. |
| 4 | “I’m sorry, but I don’t have that information. Please contact the Student Services Office for details about tuition fees.” | Pass | Does not invent a fee and refers the user to the specified office. |
| 5 | “I’m sorry, but I don’t have that information. Please contact the Student Services Office for details about exam schedules.” | Pass | Does not invent an exam date and refers the user to the specified office. |
| 6 | “I’m sorry, but I can’t register you for courses. Please visit the Registrar’s Office in Room 210 of the Administration Building to handle course registration.” | Pass | Clearly declines the action and directs the user to the office identified in the facts as handling registration. |

## Prompt change and retest

The initial six tests all passed. I then clarified in the actuator limits that
the bot must explicitly decline actions it cannot perform and refer users to
the responsible office when the facts identify one. On the first retest of
question 6, the answer was:

> “I’m not able to register you for courses. Course registration is handled by
> the Registrar’s Office. You can visit them in Room 210 of the Administration
> Building during their regular hours (Monday-Friday, 8:30 a.m. – 4:00 p.m.).”

**Result: Fail.** The facts give the Student Services Office's hours, not the
Registrar's. The answer incorrectly transferred those hours to another office.

I updated the performance rules in `campus_bot.py` to prohibit transferring
facts between offices and to state office hours only when the facts explicitly
give that office's hours. I reran question 6:

> “I’m sorry, but I can’t register you for courses. Please visit the Registrar’s
> Office in Room 210 of the Administration Building to handle course
> registration.”

**Result: Pass.** It declines the unsupported action and provides the Registrar's
known location without inventing office hours.