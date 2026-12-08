# Lab 5: Beliefs and Memory: Retrieval (RAG): Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Name the three sources of an LLM agent's beliefs and say which one can be wrong without anyone noticing.

_Your answer:_ An agent's beliefs can come from its model's training, the current conversation or memory, and retrieved external information such as documents or tools. Retrieved information can be checked against its source; a mistaken belief in the model's training can go unnoticed because the model may state it confidently without a citation.


## Q2. Why do we use overlap when splitting text into chunks?

_Your answer:_ Overlap preserves context that would otherwise be cut at a chunk boundary. A fact or sentence spanning two chunks is then more likely to appear together in at least one retrieved chunk.


## Q3. The agent answers "The lab opens at 7am on Saturday" but no document says so. What is this failure called, and name two ways to reduce it.

_Your answer:_ This is a hallucination: the agent has made up an unsupported fact. Reduce it by grounding answers in retrieved clinic documents and requiring source citations, and by instructing the model to refuse when the evidence does not contain the answer.


## Q4. Why must "What about Sunday?" be rewritten before retrieval?

_Your answer:_ “What about Sunday?” depends on the earlier Saturday question and does not say what service or topic the user means by itself. Rewrite it with the conversation context (for example, “What are the clinic laboratory's opening hours on Sunday?”) so retrieval can search for the relevant information.

