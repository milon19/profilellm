# ProfileLM

A small LLM that anyone can fine-tune on their own CV and profile to help with job and
university search, built by learning PyTorch from scratch in this same repo.

This repo holds the whole path. `chapters/` has twelve stages of PyTorch lessons, from tensors to a
mini-GPT written by hand, then LoRA fine-tuning of a small open model. `src/profilelm/` will hold
the ProfileLM project itself.

Course book (theory and diagrams): https://claude.ai/artifact/VTMhps11BZHkE3aVKzfzSf
Progress: [progress/PROGRESS.md](progress/PROGRESS.md) · test status: [progress/STATUS.md](progress/STATUS.md)

## Setup (each Mac, once)

```bash
git clone https://github.com/milon19/profilellm.git
cd profilellm
uv sync                                          # creates .venv from uv.lock
uv run python -c "from journey import get_device; print(get_device())"   # should print: mps
uv run progress                                  # course status
```

In PyCharm: Open the folder, then Settings > Project > Python Interpreter > Add Interpreter >
Add Local Interpreter > uv (or "existing" and pick `.venv/bin/python`).
Mark `src` as Sources Root (right-click > Mark Directory as) so imports resolve.

## Daily loop on either Mac

```bash
git pull                     # get work from the other Mac
claude                       # open Claude Code in the repo, then type /start
# ... study, write code ...
/wrap                        # logs the session and offers to commit + push
```

## Claude Code commands

Claude Code reads `CLAUDE.md` and acts as a tutor: it explains and gives hints but does not
write your exercise code.

| Command | What it does |
|---|---|
| `/start` | Pull, show where you are and what's next, ask a warm-up question |
| `/lesson ch02` | Teach a chapter step by step; creates its folder, stubs and tests |
| `/explain broadcasting` | Simple explanation with shapes and a tiny example |
| `/hint ch01 5` | Hint for exercise 5, in 3 levels, never the full code |
| `/check ch01` | Runs tests, explains failures, asks checkpoint questions, updates progress |
| `/quiz weak` | 5 questions one at a time on your weak spots, logs the score |
| `/solution ch01 5` | Shows a solution in chat after a real attempt |
| `/wrap` | Logs the session in PROGRESS.md, proposes a commit, pushes on your OK |

## Layout

```
chapters/
  ch01_tensors/
    README.md            goals and checkpoint
    playground.py        type the lesson code here
    exercises.py         stubs: you write the code
    test_exercises.py    checks (uv run pytest chapters/ch01_tensors)
    notes.md             your answers to "why" questions
  _template/             copied by /lesson for new chapters
src/journey/             shared helpers: get_device(), sync(), progress tracker
src/profilelm/           the ProfileLM project (built from Stage 8 onward)
progress/                PROGRESS.md (your log) + STATUS.md (auto)
.claude/commands/        the tutor slash commands
CLAUDE.md                tutor rules for Claude Code
```
