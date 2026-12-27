# 00/02 Git and collaboration

Lesson: [docs/en.md](../02-git-and-collaboration/docs/en.md) · Status: in progress · Terms: [GLOSSARY](../../../notes/GLOSSARY.md)

## Problem

I run many small experiments. When a change makes things worse, I need to get back to the version that worked.
Git keeps a history of saved versions. Each one is a **commit**.

## Mental model

```
your files  --git add-->  staging area  --git commit-->  history  --git push-->  GitHub
(I edit)                  (next commit)                  (my Mac)                (online copy)
```

- `git add` takes a photo of the file as it is right now.
- `git commit` saves the photos in staging. It does not look at my files again.
- `git push` sends my commits to GitHub.

## What I got wrong, then fixed

I write `lr = 0.1`, run `git add`, change it to `lr = 0.5`, then commit. Which value is saved?

- My first answer: `0.5`, because I had the jobs of add and commit swapped.
- Correct: `0.1`. That was the staged version; `0.5` was never staged.
- To save `0.5`, run `git add` again before the commit.

## What not to commit

| File | Why |
|---|---|
| Model files (`.pt`, `.pth`, `.safetensors`) | Often huge; GitHub blocks files over 100 MB |
| `.venv` | Large and easy to recreate |
| `.env`, API keys, passwords | Anyone who can see the repo can use them |

List them in `.gitignore`. It only affects files git is not tracking yet.

**If a key gets pushed:** deleting the file is not enough, because old commits still contain it.
Rotate the key first: cancel the old one and create a new one. (I got this right.)

## Commands

| Command | What it does |
|---|---|
| `git status` | Show what is changed and what is staged |
| `git add file.py` | Stage the file as it is now |
| `git commit -m "message"` | Save what is staged |
| `git push` | Send commits to GitHub |
| `git log --oneline` | List commits, newest first |

## Questions I still have

- (add here)
