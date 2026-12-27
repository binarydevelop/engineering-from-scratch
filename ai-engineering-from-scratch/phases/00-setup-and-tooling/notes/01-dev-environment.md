# 00/01 Dev environment

Lesson: [docs/en.md](../01-dev-environment/docs/en.md) · Status: covered · Terms: [GLOSSARY](../../../notes/GLOSSARY.md)

## Problem

I install a library, run my code, and Python says `No module named ...`.
Usually the library went into one Python and I am running another.

## Prerequisites

- **Interpreter**: the program that reads a `.py` file and runs it. `python3` is one.
- **PATH**: the list of folders my terminal searches, in order, when I type a command. First match wins.
- **Library / package**: code someone else wrote that I download. numpy is one.
- **Package manager**: the tool that downloads and installs libraries. Python has `pip` and `uv`; Node has `npm`.

## First principles

1. Python is just a program, so a computer can have several.
2. Each Python has its own folder of installed libraries, called `site-packages`.
3. `import numpy` searches the folders of the Python that is running, not every Python's folders.
4. One folder holds only one version of numpy, so two projects can clash.
5. So each project gets its own private folder: a **virtual environment** (venv), in `.venv`.

## Mental model

```
type "python3"
      |
      v
search PATH, first match wins
      |
      +-- venv active -----> .venv Python 3.12 --> .venv's site-packages (numpy)
      |
      +-- venv not active -> Python 3.14 --------> its own site-packages (no numpy)
```

Activating a venv puts `.venv/bin` at the front of PATH, for that terminal window only.

## The four layers

```
4. Libraries          numpy                 <- what my code imports
3. Language runtime   Python 3.12           <- what runs my code
2. Package manager    uv                    <- what installs things
1. System             macOS, terminal, git  <- what everything sits on
```

When something breaks, find the layer. "No module named numpy" looks like layer 4,
but mine was layer 3: the wrong Python was running.

## What I built

A working venv for this course: Python 3.12, numpy 2.5.5.

## What I observed when it broke

I activated the old venv, but `which python3` still showed Python 3.14.

- The address saved inside `.venv/bin/activate` was out of date, probably because the course folder had been moved.
- The terminal found nothing at that address, so it used the next Python on PATH: 3.14.
- `uv` had installed numpy into the course's `.venv`, but 3.14 was running, so the import failed.
- Fix: recreate the venv.

**What I got right:** a new venv has no libraries; numpy was in a different place from where Python was looking.

**What to sharpen:** the venv *was* in the course folder. Only its saved address was wrong. Python was looking in 3.14's folder, not in another venv.

## Setup check: predicted, then confirmed

`verify.py --route ml-foundations` checks Python, git and numpy.

| Venv | Python used | Result |
|---|---|---|
| Not activated | 3.14 | 2/3, numpy fails |
| Activated | 3.12 | 3/3 |

I predicted that it fails without the venv and works with it. I also worked out that a new terminal window starts without the venv.

## Commands

Run from the course folder.

| Command | What it does |
|---|---|
| `source .venv/bin/activate` | Use this project's Python in this terminal |
| `which python3` | Show which Python will run |
| `uv pip install numpy` | Download numpy into the venv |
| `deactivate` | Stop using the venv |
| `uv venv --clear --python 3.12` | Delete the venv and make a new one (libraries must be reinstalled) |

## Gotchas

- The `(ai-engineering-from-scratch)` in the prompt does not prove the venv works. Check `which python3`.
- Activate again in every new terminal window.
- If the project folder moves, recreate the venv.

## Homework (skipped for now, kept for practice)

1. **Warm-up:** in my own words, what does `source .venv/bin/activate` change, and what does it not change?
2. **Application:** make a second project with numpy 1.26.4 and show that this course still has its own version.
3. **Stretch:** in a new terminal, without activating, run `.venv/bin/python3 -c "import numpy; print(numpy.__version__)"`. Predict first, then explain the result.

My answers:

- (add here)

## Questions I still have

- (add here)
