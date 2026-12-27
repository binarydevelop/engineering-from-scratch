# Virtual environments: what, why, when, how

Related: [Dev environment](01-dev-environment.md) · [Package managers](01-package-managers.md) · [Glossary](../../../notes/GLOSSARY.md)

## What is it?

A virtual environment (venv) is a **private Python setup for one project**.
It is just a folder, usually called `.venv`, inside the project.

```
my-project/
  main.py                 <- my code
  .venv/
    bin/python3           <- the Python this project uses
    lib/.../site-packages <- the libraries this project uses
```

It is not a virtual machine and not Docker. My code still runs directly on my Mac.
Only the choice of Python and its libraries is separate.

## Why does it exist?

One Python has one library folder, and that folder holds one version of each library.

```
Without venvs:  Project 1 needs numpy 1 --+
                                          +--> one shared folder --> clash
                Project 2 needs numpy 2 --+

With venvs:     Project 1 --> its own .venv --> numpy 1
                Project 2 --> its own .venv --> numpy 2
```

## When do I use one?

| Situation | Use a venv? |
|---|---|
| A project that installs any library | Yes, one per project |
| Following a course or tutorial | Yes, one for the course |
| A tiny script using only what comes with Python | Not needed |

Simple rule: **about to install something? Be in a venv first.**

## How do I use one?

**Once per project: create it**

```bash
cd my-project
uv venv --python 3.12
```

**Every new terminal window: activate it**

```bash
source .venv/bin/activate
which python3        # should end in my-project/.venv/bin/python3
```

**Work as normal**

```bash
uv pip install numpy
python3 main.py
```

**When finished: turn it off, or just close the window**

```bash
deactivate
```

## Compared with Node

| | Node | Python |
|---|---|---|
| Libraries live in | `node_modules` | `.venv/.../site-packages` |
| Separate per project? | Automatically | Only if I create a venv |
| Extra step | None | Activate in each new terminal |

## Rules to remember

- Don't put my own code inside `.venv`.
- Don't commit `.venv` to git. Commit the list of libraries instead ([how](01-package-managers.md#sharing-the-list-of-libraries)).
- A venv is disposable. If it breaks or the project folder moves, delete it and make it again.

## If something goes wrong

`No module named ...`? Check in this order:

1. `which python3`: am I using the venv's Python? If not, activate.
2. `uv pip list`: is the library in the list? If not, install it.
3. Still wrong after activating? Recreate the venv with `uv venv --clear --python 3.12`, then reinstall the libraries.
