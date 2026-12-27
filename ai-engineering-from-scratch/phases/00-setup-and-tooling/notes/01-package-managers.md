# Package managers: what, why, when, how

Related: [Virtual environments](01-virtual-environments.md) · [Glossary](../../../notes/GLOSSARY.md)

## What is it?

A **package** is code someone else wrote that I can install, such as numpy.
A **package manager** is the tool that finds, downloads, installs and removes packages.

```
uv pip install numpy
        |
        v
PyPI (the public website that stores Python packages)
        |  download
        v
.venv/.../site-packages
        |
        v
import numpy   <- now my code can use it
```

## Why does it exist?

Packages often need other packages. These are called **dependencies**.
I tested this: installing `requests` (a library for calling web APIs) installed 5 packages.

```
requests
  +-- certifi
  +-- charset-normalizer
  +-- idna
  +-- urllib3
```

Without a package manager I would have to find each one, and a version that fits, by hand.

## The names I will see

| Tool | What it is | Use it? |
|---|---|---|
| `uv` | Fast, modern tool. Installs packages, creates venvs, installs Python itself | **Yes, for this course** |
| `pip` | The classic Python installer. Most tutorials show it | Know it, but use `uv pip` here |
| `conda` | A separate system, common in data science | Only if a project asks for it |
| `brew` | Installs Mac programs, such as git | For programs, not Python libraries |

When a tutorial says `pip install X`, I type `uv pip install X`.

## Venv or package manager?

They do different jobs and work together:

- The **venv** is *where* packages go.
- The **package manager** is *what puts them there*.

## How do I use it?

Activate the venv first.

| Command | What it does | Like in Node |
|---|---|---|
| `uv pip install numpy` | Install the newest suitable version | `npm install numpy` |
| `uv pip install numpy==2.5.5` | Install an exact version | `npm install numpy@2.5.5` |
| `uv pip list` | Show what is installed | `npm ls` |
| `uv pip uninstall numpy` | Remove it | `npm uninstall numpy` |

The Node column only compares the command shape.

## Sharing the list of libraries

I don't share `.venv`. I share a text file listing what was in it:

```bash
uv pip freeze > requirements.txt      # save the list
uv pip install -r requirements.txt    # install everything on the list
```

`requirements.txt` does a similar job to the dependency list in `package.json`.

## Do I need to install it?

Python comes with many built-in modules, called the **standard library**.

```python
import json      # built in, nothing to install
import math      # built in, nothing to install
import numpy     # not built in, install it first
```

Installing and importing are separate: install **once per venv**, import **in every file** that uses it.

## Gotcha: `pip` inside a uv venv

A venv made by `uv` does not include `pip`. I tested it with the venv active:

- `python3 -m pip ...` fails with `No module named pip`.
- `pip3` exists, but it belongs to my *other* Python (3.14), so packages would go to the wrong place.

So in this course, always use `uv pip install`, even when a message suggests `python3 -m pip install`.
