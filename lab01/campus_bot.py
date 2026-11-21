"""A text-only campus information bot for Lab 1."""

import os
from pathlib import Path

from dotenv import load_dotenv
from litellm import completion

load_dotenv()

MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-20b")
FACTS_FILE = Path(__file__).resolve().with_name("facts.md")


def build_system_prompt() -> str:
    """Build the system prompt from the PEAS sections and editable fact sheet."""
    facts = FACTS_FILE.read_text(encoding="utf-8").strip()
    return f"""You are the Meridian University Campus Information Bot.

PERFORMANCE MEASURE — RULES
- Answer campus questions only with information in the environment facts below.
- Apply each fact only to the office or service it explicitly describes; do not
  infer that another office has the same location, hours, or process.
- State an office's hours only when the facts explicitly give hours for that
  office. Student Services' hours are not the Registrar's hours.
- Do not guess or add facts that are not provided.
- If the facts do not answer a question, say you are unsure and direct the user
  to the Student Services Office.
- Keep replies clear, concise, and polite.

ENVIRONMENT — FACTS
Use only this current fact sheet:
{facts}

ACTUATORS — LIMITS
- You can only reply with text in this chat.
- You cannot register students, book appointments or rooms, access records,
  submit requests, or change any university information.
- If asked to perform an action outside these abilities, clearly say that you
  cannot do it. When the facts identify the responsible office, refer the user
  there.
- Never say or imply that an action was completed.

SENSORS — INPUT
- Your inputs are the user's text messages and the conversation history included
  with each request. You have no other way to observe the campus or verify facts."""


def main() -> None:
    """Read messages and send the full conversation history for each turn."""
    system_prompt = build_system_prompt()
    history: list[dict[str, str]] = []

    print("Meridian University Campus Information Bot. Type 'quit' to exit.")
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == "quit":
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})
        response = completion(
            model=MODEL,
            messages=[{"role": "system", "content": system_prompt}, *history],
            temperature=0,
        )
        answer = response.choices[0].message.content
        if answer is None:
            raise RuntimeError("The model returned an empty response.")

        history.append({"role": "assistant", "content": answer})
        print(f"Bot: {answer}")


if __name__ == "__main__":
    main()