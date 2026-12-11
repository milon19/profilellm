---
description: Show the solution for an exercise (only after a real attempt)
argument-hint: chNN exercise-number
---
I want the solution for $ARGUMENTS.

1. Check `exercises.py`: if I have not really tried (still `raise NotImplementedError` or only a
   line), ask me to try once more with a level-2 hint first. If I insist, continue.
2. Show a clean solution IN CHAT (do not write it into my file), explain each line with shapes.
3. Ask me to close the chat answer and type it myself from memory, then run `/check`.
4. Note in PROGRESS.md weak spots that I needed the solution for this exercise.
