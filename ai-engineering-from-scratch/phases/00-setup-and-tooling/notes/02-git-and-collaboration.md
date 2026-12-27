# 00/02 Git and collaboration

Lesson: [docs/en.md](../02-git-and-collaboration/docs/en.md) · Status: covered · Terms: [GLOSSARY](../../../notes/GLOSSARY.md)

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

## Branches

A branch is a separate line of commits, used to try something without touching `main`.
It is only a name pointing at a commit, not a full copy of the project.

```
main:         A              lr = 0.1
               \
experiment:     B            lr = 0.5
```

- `git checkout main` changes which branch I am looking at. It combines nothing.
- `git merge experiment` brings the commits from `experiment` into the branch I am on.
- If the experiment fails, I switch back to `main`. There is nothing to undo, because `main` never changed.

**What I got wrong, then fixed:** I said `main` shows `0.1` "because it was merged". Nothing had been merged.
It shows `0.1` because `main` never received the change. After the merge it shows `0.5`.

## Commands

| Command | What it does |
|---|---|
| `git status` | Show what is changed and what is staged |
| `git add file.py` | Stage the file as it is now |
| `git commit -m "message"` | Save what is staged |
| `git push` | Send commits to GitHub |
| `git checkout -b experiment` | Create a branch and switch to it |
| `git checkout main` | Switch to `main` |
| `git merge experiment` | Bring `experiment` into the current branch |
| `git log --oneline` | List commits, newest first |

## Homework (optional)

1. **Warm-up:** in one sentence each, what do `add`, `commit`, `push`, `checkout` and `merge` do?
2. **Application:** in a practice folder, make a branch, change a file, commit, switch back, then merge. Check the file with `cat` at each step.
3. **Stretch:** both `main` and `experiment` change the same line to different values. What do you think happens on merge? Try it.

## Questions I still have

- (add here)
