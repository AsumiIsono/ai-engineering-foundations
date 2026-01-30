# Chapter 4 – Architecture Choices for LLM Systems

This document summarizes my understanding of Chapter 4 of
"O'Reilly – AI Engineering", focusing on architectural decision-making
rather than implementation details.

The key question of this chapter is:
**How should we choose between prompting, RAG, fine-tuning, and tool use?**

---

## Overview of Options

LLM-based systems can be roughly categorized into the following approaches:

- Prompt-only
- Retrieval-Augmented Generation (RAG)
- Fine-tuning
- Tool / function calling

Each option has different trade-offs in cost, accuracy, maintainability,
and development speed.

---

## Comparison Table (My Interpretation)

| Aspect | Prompt-only | RAG | Fine-tuning |
|------|-------------|-----|-------------|
| Initial cost | Low | Medium | High |
| Time to prototype | Very fast | Fast | Slow |
| Domain knowledge | Weak | Strong (externalized) | Strong (internalized) |
| Updatability | Easy | Easy (update data) | Hard (retrain required) |
| Hallucination risk | High | Medium | Medium |
| Explainability | Low | Medium (sources available) | Low |
| Operational complexity | Low | Medium | High |

---

## My Decision Order

Based on the chapter and my own reasoning, I would generally try:

1. **Prompt-only**
   - Validate whether the problem is even solvable with LLMs
   - Understand failure modes quickly
2. **RAG**
   - Introduce external knowledge when correctness matters
   - Keep knowledge updates cheap and explicit
3. **Fine-tuning**
   - Only after query patterns and errors are stable
   - When prompts and RAG are no longer sufficient

This order minimizes irreversible cost while maximizing learning.

---

## Why Fine-tuning Comes Last

Fine-tuning is often perceived as a powerful solution, but Chapter 4
highlights several risks:

- High cost and long iteration cycles
- Difficulty in understanding *why* behavior changes
- Risk of encoding outdated or biased knowledge

From an engineering perspective, fine-tuning reduces flexibility.
Therefore, it should be used only when the problem is well understood
and relatively stable.

---

## Tool / Function Calling Perspective

Tool use is not a replacement for RAG or fine-tuning.

Instead, it should be seen as:
- A way to **extend LLM capabilities**
- A mechanism to offload deterministic tasks
  (e.g., calculations, database queries)

In practice, tool use often complements RAG rather than replaces it.

---

## Example Use Case Mapping

For an internal QA assistant over company documents:

- Step 1: Prompt-only prototype to observe user behavior
- Step 2: RAG with document retrieval and citation
- Step 3: Tool use for structured data queries
- Step 4: Consider fine-tuning only if language patterns stabilize

---

## Key Insight from This Chapter

Designing LLM systems is less about choosing the "best model" and more
about choosing **which uncertainty to accept**:

- Prompting accepts linguistic uncertainty
- RAG accepts retrieval uncertainty
- Fine-tuning accepts training uncertainty

Architecture is about deciding which uncertainty is easiest to manage.