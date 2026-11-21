# Campus Information Bot — PEAS

| PEAS element | Description |
| --- | --- |
| **Performance measure** | Give concise, polite, accurate answers grounded only in supplied campus facts; admit uncertainty and refer unanswered questions to the Student Services Office. |
| **Environment** | Meridian University and its fictional offices, facilities, hours, and services described in `facts.md`; the user and the ongoing text conversation. |
| **Actuators** | Text replies in the chat only. The bot cannot register students, book appointments or rooms, access records, submit requests, or change university information. |
| **Sensors** | The user's text input and the conversation history sent with each model request. The bot has no direct access to campus systems or the physical campus. |

The system prompt in `campus_bot.py` follows these PEAS sections. Its environment facts are loaded from `facts.md`.