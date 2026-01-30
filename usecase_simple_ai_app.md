# Simple LLM Application – Conceptual Use Case

This document describes a hypothetical but realistic LLM-based application.
The purpose is not to build a full product, but to clarify **design decisions**
using the ideas from "AI Engineering" (Chapters 1–4).

---

## Problem Statement

In many organizations, internal documents such as manuals, guidelines,
and specifications are scattered across PDFs and files.

Employees often:
- Do not know where to look
- Spend time searching manually
- Receive outdated or incomplete answers

The goal is to support **question answering over internal documents**
using an LLM-based system.

---

## Non-Goals

This system does NOT aim to:
- Replace official documentation
- Guarantee perfect correctness
- Support complex reasoning or planning

The focus is on **assistive usage**, not automation.

---

## Initial Requirements

- Input: Natural language questions
- Output: Natural language answers
- Knowledge source: Internal documents (PDF, text)
- Constraints:
  - Answers should be grounded in documents
  - System should be cheap to update
  - Architecture should be explainable to non-ML engineers

---

## Step 1: Prompt-only Prototype

### Why start here

Before adding complexity, I would first test:
- Are users asking questions LLMs can handle?
- What kinds of mistakes occur?
- Is the language of documents suitable?

### Expected outcome

- Fast validation
- High hallucination risk
- No grounding or citations

This step is mainly for **learning failure modes**, not for deployment.

### Failure example:

The model confidently produced plausible but incorrect answers
when the required information was not present in the prompt.

---

## Step 2: Introduce RAG

### Motivation

Prompt-only approaches fail when:
- Correctness matters
- Domain knowledge is required
- Answers must be explainable

RAG externalizes knowledge and allows:
- Explicit data updates
- Source attribution
- Reduced hallucinations

### Design choice

- Chunk documents by semantic boundaries
- Embed and store vectors
- Retrieve top-k relevant chunks per query

This keeps domain knowledge **outside the model**.


### Failure example:

Relevant documents existed, but poor chunking caused the retriever
to return incomplete or misleading context.

---

## Step 3: Tool / Function Calling

### When tools become useful

Some questions are better answered by:
- Structured queries (databases)
- Deterministic logic (calculations)

Instead of forcing the LLM to reason internally,
tool calling allows delegation to reliable systems.

### Position in architecture

Tool use complements RAG:
- RAG for unstructured knowledge
- Tools for structured data and actions

### Failure example:

Ambiguous user queries led to incorrect tool selection,
causing unexpected or inconsistent results.

---

## Step 4: Considering Fine-tuning (Optional)

Fine-tuning would only be considered if:
- Query patterns stabilize
- Prompts and RAG are insufficient
- Costs and maintenance are justified

Even then, fine-tuning would focus on:
- Response style
- Domain-specific phrasing
- Error reduction for known patterns

It is not the default solution.

### Failure example:

The fine-tuned model overfit common query patterns
and performed worse on slightly different inputs.

---

## Architecture Summary

The system evolves incrementally:

1. Prompt-only (learning phase)
2. RAG (knowledge grounding)
3. Tool use (capability extension)
4. Fine-tuning (last resort)

Each step adds cost and complexity,
so progression should be driven by observed failures.

---

## Key Design Insight

This use case reinforces the idea that:
**LLM system design is about managing uncertainty, not eliminating it.**

The role of architecture is to choose
which uncertainties are acceptable and controllable.

## Why This Matters in Real Projects (My Context)
In real projects, especially in enterprise environments,
I often see pressure to jump directly to complex solutions
such as fine-tuning or large frameworks.

This use case reflects my belief that:
- Early learning is more valuable than early optimization
- Observing failure modes is a necessary design step
- Architecture should evolve based on evidence, not assumptions
