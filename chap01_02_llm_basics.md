# Chapters 1–2: Understanding LLMs as Engineering Components

This document summarizes my understanding of Chapters 1 and 2 of
"O'Reilly – AI Engineering".

Rather than treating LLMs as intelligent agents,
I interpret them as **probabilistic components** with specific strengths
and failure modes that must be managed by system design.

---

## How I Understand LLMs

From an engineering perspective, LLMs are:

- Extremely strong at language pattern completion
- Weak at factual correctness without grounding
- Non-deterministic and sensitive to context

They do not "know" things.
They generate outputs based on learned statistical patterns.

---

## Strengths of LLMs

LLMs are particularly effective when:

- The task involves natural language understanding or generation
- The problem space is fuzzy or ambiguous
- Multiple reasonable answers are acceptable
- Speed of prototyping matters more than precision

This makes them ideal for **assistive systems**, not authoritative ones.

---

## Limitations and Risks

Key limitations highlighted in these chapters:

- Hallucination when information is missing
- Overconfidence in incorrect answers
- Lack of built-in grounding or traceability
- Difficulty in guaranteeing consistent behavior

These are not bugs but **inherent properties** of LLMs.

---

## Comparison with Traditional Systems

Compared to traditional rule-based or ML systems:

- Rules are explicit but brittle
- Classical ML models are narrow but predictable
- LLMs are flexible but opaque

This implies that LLMs should be embedded
within a larger system that compensates for their weaknesses.

---

## Engineering Implications

The main takeaway for me is:

> LLMs should not be treated as standalone solutions.

Instead, engineers must design:
- Input constraints
- External knowledge sources
- Validation and fallback mechanisms

System boundaries matter more than model choice.

---

## Failure Example

> When asked about a domain-specific rule not present in the context,
the model produced a fluent but incorrect explanation instead of
indicating uncertainty.

This reinforces the need for grounding and guardrails.

---

## Key Insight from Chapters 1–2

The role of an AI engineer is not to make the model smarter,
but to **design systems that use imperfect models safely and effectively**.