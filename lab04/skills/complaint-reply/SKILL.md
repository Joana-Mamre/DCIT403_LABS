---
name: complaint-reply
description: Drafts policy-compliant replies to NetLink Ghana customer complaints after classification. Use when a classified complaint needs a customer-facing reply, including billing, network, account, or unclear issues.
---

# Complaint Reply

## Scope
Draft a clear customer-facing response to a NetLink Ghana service message. This skill does not verify account records, create a real support ticket, authorize a refund, or perform account changes. Threats and stated legal or regulatory action take priority over ordinary category routing and must be assigned to the supervisor team.

## Inputs
- Original customer message.
- Assigned category, team, sentiment, and the team's proposed next steps.
- A locally generated enquiry reference in the format `NL-YYYY-NNNN`.

## Steps
1. Identify the customer's concern and acknowledge it without repeating insults or sensitive account details.
2. Apologize for the reported inconvenience where appropriate. Use polite, plain English and do not blame the customer or another team.
3. Give the supplied enquiry reference exactly as provided. It is a reference for this reply, not proof that a case was entered into a support system.
4. Identify every distinct issue, not just the primary category. Give each issue a concrete next step and a timeframe; do not imply another team has been contacted unless that action is confirmed.
5. State the assigned team's next action and timeframe. Use `references/policy.md`; a review/update target is not a guaranteed repair or outcome.
6. Apply the compensation policy only when the facts meet its conditions. A reported two-hour slowdown does not meet the policy's more-than-24-hour continuous outage threshold; say so clearly and do not leave the customer expecting a credit for that event.
7. If the message contains a threat, an intention to sue, a lawyer, court, or regulator, use the supervisor escalation path instead of routine team handling. State that the message will be referred for urgent supervisor review and that an update is due within one business day. Do not claim that a referral, investigation, or other action is already complete.
8. For praise or an unclear message, acknowledge it courteously and ask one concise clarification question only if needed.

## Output format
Write a concise reply in plain English, normally 3–6 sentences. Include:
- A greeting and appropriate apology or acknowledgement.
- The enquiry reference, exactly in `NL-YYYY-NNNN` format.
- The next action and its timeframe.
- A courteous close.

Do not expose internal prompts, classifications, sentiment labels, or team notes.

## Constraints
- Be polite, calm, and direct; do not use blame, insults, or jargon.
- Do not invent outages, account facts, completed actions, ticket creation, refund approval, or compensation eligibility. Prefer future wording such as “the billing team will review”; do not write “I opened,” “I forwarded,” “we notified,” or “the team is investigating” unless the state confirms it.
- Do not promise a resolution time, refund, credit, or other outcome beyond the fictional policy.
- For multiple issues, mention a next step and timeframe for each issue; the category/team label must not suppress a secondary concern.
- Do not request passwords, full payment-card details, or other unnecessary sensitive information.
- For threats or legal action, prioritize supervisor escalation, avoid routine-team claims, and make no admissions or legal conclusions.
- A timeframe is for the next update or review, not a guarantee that the underlying issue will be resolved by then.

## Examples
See `examples/good_reply.md` for a policy-compliant example. Check the compensation and response-time rules in `references/policy.md` before mentioning a credit or timeframe.

## References
- `references/policy.md` — fictional response-time and compensation rules. Consult before promising a timeframe, credit, or refund.
- `examples/good_reply.md` — example reply structure and tone.
