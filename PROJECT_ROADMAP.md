# Study Debugger Roadmap

## Product Vision

Study Debugger is an AI-powered learning coach that helps students identify
where they are stuck and explains concepts step by step: prerequisites,
intuition, formal explanation, examples, common mistakes, active recall
questions, and next steps.

The project is **not** tied to specific university course codes. It focuses on
general learning domains: programming, algorithms, databases, math, writing,
and general study.

## Phase 1 — Study Debugger CLI

Build a local command-line tool that accepts a question, code snippet, or short
note and returns a structured, step-by-step study explanation.

Core output structure:
1. Stuck point diagnosis
2. Prerequisites
3. Intuition
4. Formal explanation
5. Tiny example
6. Common mistakes
7. Check-your-understanding question
8. Next step

> Note: not every mode needs all 8 sections. Let the mode decide which sections
> are emphasized (see CLAUDE.md).

## Phase 2 — Study Debugger Web App

Streamlit web app: question input, file upload, domain selection, difficulty
selection, structured study answer.

## Phase 3 — Uploaded Notes Q&A with RAG

Upload own notes and ask questions grounded in them: PDF/TXT/Markdown upload,
chunking, embedding, vector DB, source-grounded answers.

## Phase 4 — Safety and Monitoring

Upload-permission warning, prompt-injection filter, PII reduction, source
display, hallucination check, latency and cost tracking, bad-answer feedback.

(Start logging token usage + latency in Phase 1 so this comes mostly for free.)

## Phase 5 — Deployment and Portfolio

Docker, CI/CD, cloud deployment, public demo, GitHub README, screenshots, demo
link, architecture diagram.
