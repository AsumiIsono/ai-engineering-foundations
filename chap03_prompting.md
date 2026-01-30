# Chapter 3: Prompting as an Engineering Activity

This document captures my understanding of Chapter 3 of
"O'Reilly – AI Engineering".

Prompting is often treated as a craft or art,
but this chapter reframes it as an **engineering tool**
with clear strengths and limitations.

---

## What Prompting Is Good At

Prompting works well when:

- The task is short-lived or exploratory
- Requirements are still unclear
- The cost of failure is low
- Fast iteration is required

It is an excellent way to test assumptions.

---

## Why Prompting Is Fragile

Despite its power, prompting is fragile because:

- Small wording changes can cause large output differences
- Prompts are difficult to version and test
- Behavior may change with model updates
- Implicit assumptions are hard to detect

This makes prompt-only systems hard to maintain at scale.

---

## Prompting vs Programming

Unlike traditional code:

- Prompts lack strict syntax or guarantees
- Outputs cannot be reliably unit-tested
- Refactoring is ambiguous

Therefore, prompts should be treated as **temporary control mechanisms**,
not permanent system logic.

---

## My Criteria for Using Prompt-only Approaches

I would rely on prompting alone when:

- The task is exploratory
- Accuracy is not critical
- Outputs are reviewed by humans

I would avoid prompt-only solutions when:

- Correctness matters
- Explanations or citations are required
- The system must be stable over time

---

## Failure Example

> A prompt that worked well in early testing
started producing inconsistent answers after the model version changed.

This highlights the operational risk of prompt-only systems.

---

## Key Insight from Chapter 3

Prompting is best viewed as a **learning and discovery tool**.

Once requirements stabilize,
architecture should shift toward more explicit mechanisms
such as RAG or tool use.