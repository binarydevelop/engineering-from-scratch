# Learn any repository with ChatGPT

Use this pack to turn a repository into an evidence-based apprenticeship: understand the fundamentals, build and debug something, then practice engineering decisions and technical leadership. Completing prompts alone does not demonstrate staff-level impact; use the artifacts and reasoning in real projects and seek feedback from teammates.

## Start here

1. Choose one repository, subject folder, or small subsystem. Do not start with the entire monorepo.
2. Paste the full prompt block from [the repository mentor](repository-mentor.md) into a new ChatGPT conversation. Fill in its starting details.
3. Supply the README, a small directory tree, and the relevant lesson or source files. A URL or local path alone does not guarantee ChatGPT can read the files. If repository tools are available, ask it to inspect the selected folder; otherwise paste or attach the requested files. Share only material you are allowed to share, excluding secrets.
4. Answer the diagnostic question and complete the first exercise before requesting more lessons.
5. Use a [focused session prompt](session-prompts.md) as a follow-up when needed.
6. End with the [checkpoint prompt](learning-checkpoint.md). Save the result and paste it into your next conversation along with current source files.

The mentor is the reusable base prompt. Session prompts inherit its teaching and evidence rules; paste the base first when starting a fresh chat.

## Start with this monorepo

Example starting details for the mentor:

```text
Repository or folder: operating-systems-from-scratch/
Selected scope: phases/01-what-is-an-operating-system/
Repository kind: learning curriculum
Current knowledge: I can write basic programs but do not understand OS internals.
Goal: Explain how an OS runs and isolates programs, then apply that understanding
to diagnosing backend services and making engineering decisions.
Time available: 45 minutes per session
Environment: [my OS and available tools]
Evidence supplied: [paste the phase README, directory tree, and first lesson]
Last checkpoint: none
```

For an application or library, replace the folder and goal with a specific behavior, such as tracing one API request, understanding a parser, or fixing a failing test. For an unfamiliar subject, learn the prerequisites before attempting architecture reviews.

## Pick the next session

| Need | Prompt in the session pack | Result to produce yourself |
| --- | --- | --- |
| Find a starting point | 1. Map and plan | Small evidence-backed learning route |
| Understand a lesson or function | 2. Learn from first principles | Explanation and prediction |
| Understand system behavior | 3. Trace execution | Execution trace with invariants |
| Practice implementation | 4. Build and test | Small change and meaningful tests |
| Investigate a failure | 5. Debug scientifically | Hypothesis log and verified fix |
| Improve technical judgment | 6. Compare designs | Decision record with tradeoffs |
| Think about production | 7. Operate and secure | Measurable operational plan |
| Practice staff-level scope | 8. Lead a cross-team initiative | RFC, alignment, and delivery plan |
| Check independent ability | 9. Review and transfer | Unseen exercise and evidence-based feedback |
| Resume later | Checkpoint prompt | Portable learning record |

A useful session rhythm is five minutes of recall, ten minutes of explanation and prediction, twenty minutes of practice, and ten minutes of review. Adapt it to your available time. Progress when you can explain, apply, debug, and transfer the idea—not when you have read every file.
