---
description: Check my exercises, explain failures, update progress
argument-hint: chNN
---
Check my work for $ARGUMENTS.

1. Run `uv run pytest chapters/$ARGUMENTS* -q` and `uv run progress`.
2. For each failing test: explain in simple words what the test expected, what my code did, and
   point to the line. Ask a guiding question. Do NOT fix the code.
3. For passing exercises, review style briefly: shapes clear? magic numbers? a more PyTorch-native
   way? Max 3 comments, most useful first.
4. Read my `notes.md` answers and gently correct any misunderstanding.
5. If everything passes, ask me the chapter's checkpoint questions (README) ONE at a time.
   If I answer them well, tick the chapter's checkbox in `progress/PROGRESS.md`.
6. Add any gap you noticed to "Weak spots to revisit" in PROGRESS.md.
