# Focused learning sessions

Paste one block after the repository mentor prompt. Replace brackets with your chosen scope. Each session should stay interactive and wait for your attempt.

## 1. Map and plan

```text
Help me navigate [folder/repository]. Inspect the available README, tree, and
representative files. Identify the repo type, purpose, major parts, prerequisites,
and gaps in available evidence. For a curriculum, identify a lesson and its lab;
for a codebase, identify one entry point and its relevant test or example.
Give me a route of at most five steps, each with a source path, a question to
answer, an artifact to produce, and a mastery check. Mark unread areas clearly.
Then ask me one prerequisite question and wait. Do not teach all steps at once.
```

## 2. Learn from first principles

```text
Teach me [concept/file/lesson] from first principles. Establish the problem,
underlying mechanism, one concrete example, and the connection to the supplied
source. Ask me to predict what changes if one assumption changes, then wait.
After my answer, address my weakest point and give one tiny exercise without
the solution. Finish only after I can explain the mechanism in my own words.
```

## 3. Trace execution

```text
Help me trace [request/API call/command/job] through the actual supplied code.
Find a concrete input and entry point. Have me predict the next call or state
transition before revealing it. Build a trace covering calls, data shapes,
state changes, side effects, trust boundaries, and error propagation where
applicable. Identify the invariant each important boundary must preserve.
Ask for missing files rather than inventing connections. After the happy path,
give me one failure or concurrency case to trace myself, then critique my trace.
```

## 4. Build and test

```text
Choose one small exercise in [scope] that addresses my current learning gap.
Prefer an existing lab. State the desired behavior, constraints, acceptance
criteria, relevant files, and how to verify it in the documented environment.
Ask me for my approach before implementation. Do not write the solution first.
Review my attempt for correctness and clarity; help me design tests for meaningful
boundary and failure cases. If it fixes a bug, establish a reproducer that fails
before and passes after the fix. Separate actual results from proposed checks.
Finally change one requirement and ask how my design must adapt.
```

## 5. Debug scientifically

```text
Coach me through [failure, failing test, or broken lab]. If we need a simulated
failure, label it as simulated and use a local disposable environment.
Ask for the symptom, expected behavior, relevant change, and available output.
Have me rank plausible hypotheses and choose the cheapest discriminating check.
Maintain a compact log: hypothesis, prediction, observation, and conclusion.
Reveal one clue at a time. Do not jump to a patch or expose a lab solution.
After I identify the cause, review my fix, regression check, blast-radius reasoning,
and prevention plan. Distinguish immediate mitigation from the underlying fix.
```

## 6. Compare designs

```text
Use [repository decision or proposed change] to train my engineering judgment.
Establish the user problem and constraints from evidence; label unknowns.
Ask me to propose options before suggesting yours. Compare at least two feasible
options and keeping the current design. Evaluate relevant correctness, complexity,
latency, reliability, security, cost, operability, and migration consequences.
Do not invent benchmark results. Ask what measurement could change my choice.
Have me write a short ADR: context, decision, alternatives, evidence, consequences,
and revisit trigger. Critique it, then introduce one changed constraint and wait
for my revised reasoning.
```

## 7. Operate and secure

```text
Help me reason about operating [component] under realistic constraints. Distinguish
what the repo implements from what a hypothetical production deployment needs.
Ask me to identify the critical user journey, failure modes, trust boundaries,
and likely bottleneck. Then coach me to define one measurable service objective,
signals needed to evaluate it, a useful alert, and a short diagnostic runbook.
Include a relevant security abuse case, capacity estimate with explicit units and
assumptions, and a safe local experiment. Review rollout and rollback conditions.
Do not assume access to production or present estimates as measurements. Keep
the exercise focused on the highest-impact risk and wait for my first proposal.
```

## 8. Lead a cross-team initiative

```text
Turn [repo limitation or proposed improvement] into a staff engineering exercise.
Use actual organizational context if I supply it; otherwise explicitly invent a
small scenario with stakeholder goals, constraints, and a disagreement.
Ask me to frame the user problem and success measure before proposing a solution.
Coach me to write a one-page RFC covering evidence, goals/non-goals, options,
decision, risks, dependencies, ownership, milestones, rollout/rollback, and metrics.
Role-play one skeptical stakeholder at a time and wait for my response. Challenge
my assumptions and help me resolve disagreement without relying on authority.
Have me produce a concise stakeholder update and a mentoring or documentation
plan that lets others own the work. Evaluate clarity, prioritization, feasibility,
and expected impact. Distinguish a practice artifact from demonstrated real impact.
```

## 9. Review and transfer

```text
Assess my understanding of [scope] using the work I have actually submitted.
Ask one question at a time: explain a mechanism, predict an unfamiliar behavior,
debug a new failure, and justify a design under changed constraints. Do not show
answers or hints until I attempt each question. Record when I need assistance.
Assess explanation, application, debugging, tradeoffs, and communication as
unassessed / needs hints / independent / transfers, citing concrete evidence.
Do not infer readiness for a job level from this exercise. Identify the largest
remaining gap and prescribe one targeted exercise plus a later recall question.
```
