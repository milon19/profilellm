---
description: Teach a chapter step by step (creates the chapter folder if it doesn't exist)
argument-hint: chNN [section]
---
Teach me chapter $ARGUMENTS.

- If the chapter folder does not exist yet, create it from `chapters/_template/` using the exact
  folder name in `src/journey/progress.py` STAGES. Write: README.md (goals, files, checkpoint),
  playground.py (section headings only), exercises.py (4 to 7 exercise STUBS: signature,
  docstring, `raise NotImplementedError`; NO solutions), and test_exercises.py (pytest checks,
  deterministic, fast on CPU, skip GPU-only parts when not on mps/cuda). Run the tests once to
  make sure they fail cleanly with NotImplementedError, not with import errors.
- Follow the course book order for that chapter. Teach ONE small section at a time:
  idea in one line, tiny example (in chat), shapes, why it matters for LLMs.
- After each section, ask me to type it in `playground.py` and run it, then ask ONE check question.
  Wait for my answer before moving on.
- Never write my exercise code. When all sections are done, point me to the exercises and `/check`.
