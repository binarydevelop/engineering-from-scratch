# My Kafka Notes

**Who these are for:** me, a complete Kafka beginner. Nothing is assumed. Every term is explained
the first time it appears, and again in `GLOSSARY.md`.

**Style rules for every note:**
- Verbose and plain-language. Prefer a long clear explanation over a short cryptic one.
- Each new word gets a definition + a real-world analogy.
- Include the actual commands run and the actual output, then explain what the output means.
- Include "mistakes / confusions" so I can see what tripped me up.
- End with questions I should be able to answer, with answers.

## Layout
- `CHECKLIST.md`: every phase of the course, with status.
- `GLOSSARY.md`: every Kafka term, in plain language. Grows each session.
- `phase-NN-name/` : one folder per phase, with a note file per lesson.
- `review.md`: shaky concepts + questions to revisit.

## Session protocol
1. **Start:** read `CHECKLIST.md` and `GLOSSARY.md`.
2. **During:** one concept at a time. Explain, show it running, then ask a check question.
3. **End:** write the lesson note, tick the checklist, add new words to the glossary,
   put anything shaky in `review.md`.

## How the course works (from `../LEARNING.md`)
Each lesson: READ, PREDICT, BUILD (in Python), RUN (in real Kafka), INSPECT, MEASURE, EXPLAIN,
MODIFY, BREAK, RECOVER, REBUILD. Since I'm new, the PREDICT step comes *after* the concept is
taught, not before.

## Lab quick reference
| Want to... | Command (run inside `kafka-from-scratch/`) |
|---|---|
| Start Kafka | `make up` (Docker Desktop must be open) |
| Stop Kafka | `make down` or `docker stop kafka-lab-single` |
| Check it works | `python3 -I phases/00-environment-and-kafka-lab/code/verify_lab.py` (needs the venv below) |
| Python venv | `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt` |
