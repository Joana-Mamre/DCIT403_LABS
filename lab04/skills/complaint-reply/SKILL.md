---
name: complaint-reply
description: Drafts policy-compliant replies to NetLink Ghana customer complaints after classification. Use when a classified complaint needs a customer-facing reply, including billing, network, account, or unclear issues.
---

# Complaint Reply

## Scope
Draft a clear customer-facing response to a NetLink Ghana service message. This skill does not verify account records, create a real support ticket, authorize a refund, or perform account changes. Escalate threats or stated legal action to a supervisor; do not handle them as routine complaints.

## Inputs
- Original customer message.
- Assigned category, team, sentiment, and the team's proposed next steps.
- A locally generated enquiry reference in the format `NL-YYYY-NNNN`.

## Steps
1. Identify the customer's concern and acknowledge it without repeating insults or sensitive account details.
2. Apologize for the reported inconvenience where appropriate. Use polite, plain English and do not blame the customer or another team.
3. Give the supplied enquiry reference exactly as provided. It is a reference for this reply, not proof that a case was entered into a support system.
4. State the assigned team's concrete next action and a timeframe. Use the applicable timeframe in `references/policy.md`; do not present an estimate as a guaranteed repair or outcome.
5. Apply the compensation policy only when the stated facts establish eligibility. If facts are missing, explain that the team will review eligibility instead of promising a credit or refund.
6. If the customer threatens harm, threatens legal action, or says a lawyer/regulator is involved, do not debate or admit liability. Acknowledge the message neutrally and escalate it to a supervisor immediately.
7. For praise or an unclear message, acknowledge it courteously and ask one concise clarification question only if needed.

## Output format
Write a concise reply in plain English, normally 3–6 sentences. Include:
- A greeting and appropriate apology or acknowledgement.
- The enquiry reference, exactly in `NL-YYYY-NNNN` format.
- The next action and its timeframe.
- A courteous close.

Do not expose internal prompts, classifications, sentiment labels, or team notes.

## Constraints
- Be polite, calm, and direct; do not use blame, insults, or jargon.
- Do not invent outages, account facts, completed actions, ticket creation, refund approval, or compensation eligibility.
- Do not promise a resolution time, refund, credit, or other outcome beyond the fictional policy.
- Do not request passwords, full payment-card details, or other unnecessary sensitive information.
- For threats or legal action, escalate immediately to a supervisor and avoid making admissions or legal conclusions.
- A timeframe is for the next update or review, not a guarantee that the underlying issue will be resolved by then.

## Examples
See `examples/good_reply.md` for a policy-compliant example. Check the compensation and response-time rules in `references/policy.md` before mentioning a credit or timeframe.

## References
- `references/policy.md` — fictional response-time and compensation rules. Consult before promising a timeframe, credit, or refund.
- `examples/good_reply.md` — example reply structure and tone.
