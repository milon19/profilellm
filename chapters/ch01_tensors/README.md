# Chapter 1: Tensors

Read Chapter 1 in the course book first:
https://claude.ai/artifact/VTMhps11BZHkE3aVKzfzSf (section "Ch 1 Tensors").

## Files

| File | What to do |
|---|---|
| `playground.py` | Type the lesson examples here yourself (1.0 to 1.8). Free space, no tests. |
| `exercises.py` | Six exercises. Replace each `raise NotImplementedError` with your code. |
| `test_exercises.py` | Checks your answers. Do not edit. |
| `notes.md` | Your own notes: what clicked, what confused you. |

## Run

```bash
uv run python chapters/ch01_tensors/playground.py   # try things
uv run pytest chapters/ch01_tensors                 # check exercises
uv run progress ch01                                # chapter status
```

In Claude Code: `/check ch01`, `/hint ch01 5`, `/explain broadcasting`.

## Checkpoint

You are done when all tests pass and you can explain, without notes:
1. what `(B, T, C)` means,
2. why `(3, 1) + (2,)` works,
3. what `dim=1` does in a sum.
