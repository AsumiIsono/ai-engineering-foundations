# AI Engineering Foundations (Ch.1–4)

This repository is a personal engineering log based on
"O'Reilly – AI Engineering", chapters 1 to 4.

The purpose of this repository is not to summarize the book,
but to translate its ideas into **practical design reasoning**
for LLM-based systems.

---

## What This Repository Is

- A record of architectural thinking for LLM applications
- A comparison of design options and their trade-offs
- A collection of small, intentional experiments and notes

This repository emphasizes **decision-making**, not implementation scale.

---

## Scope

The focus is on early-stage LLM system design, including:

- Strengths and limitations of large language models
- Prompt design as an engineering activity
- Architectural trade-offs between:
  - Prompt-only approaches
  - Retrieval-Augmented Generation (RAG)
  - Fine-tuning
  - Tool / function calling

---

## Repository Structure
├── README.md
├── chap01_02_llm_basics.md
├── chap03_prompting.md
├── chap04_architecture_choices.md
└── usecase_simple_ai_app.md
∟--rag
 ∟--minimalRAG.py
 


---

## Key Takeaways (My Perspective)

- Prompting is an effective exploration tool but a fragile foundation.
- RAG provides a practical balance between accuracy and flexibility.
- Fine-tuning should be considered only after failure modes are understood.
- Tool use extends LLM capabilities but introduces new coordination risks.
- Designing LLM systems is fundamentally a **system design problem**.

---

## Example Use Case

A conceptual internal QA assistant over domain-specific documents:

- Initial validation with prompt-only prototyping
- Knowledge grounding via RAG
- Capability extension using tool calling
- Fine-tuning as a last-resort optimization

Each step is driven by observed failures rather than assumptions.

---

## Design Philosophy

LLM systems are inherently uncertain.
The role of architecture is not to eliminate uncertainty,
but to decide **which uncertainty is acceptable and manageable**.

---

## Notes

- This repository evolves as I read further chapters
  and apply the ideas to real or hypothetical systems.
- Code examples are intentionally minimal and illustrative.
- A minimal RAG example is included to illustrate the architecture,
not to provide a production-ready implementation.