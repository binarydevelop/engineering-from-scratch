# Phase 01: Why Kafka Exists

Date: 2026-12-14 · Status: concept + experiment done (Modify-it exercise pending)
Course file: `phases/01-why-kafka-exists/docs/en.md` · Script: `phases/01-why-kafka-exists/code/direct_coupled_services.py`

## The big idea in one paragraph
When services call each other directly and wait for answers (**synchronous, point-to-point**), a
slow or broken downstream service turns directly into a slow or broken upstream service. Kafka
fixes this by putting a **durable log** in the middle: the upstream service just *appends* a record
("order placed") and moves on; every downstream service *reads the log at its own pace*. The writer
no longer knows or cares who reads, how fast, or whether they are even running right now.

Course motto: *"Synchronous point-to-point connections turn downstream latency spikes into
upstream system outages."*

## The scenario (an online shop)
When a customer clicks **Buy**, the **Checkout** service must notify four others:

| Service | Job | Normal time |
|---|---|---|
| Inventory | reserve the item | 10 ms |
| Payment | charge the card | 30 ms |
| Analytics | record the sale for reports | 5 ms |
| Email | send confirmation | 15 ms |

### Design A: the fragile web (synchronous direct calls)
Checkout calls each service in turn and waits for each answer before calling the next, like a
waiter walking to four kitchen stations one after another and only returning to the customer once
every station has replied.

```
Checkout ─► Inventory ─► Payment ─► Analytics ─► Email ─► "Done!" to the customer
            (waits)      (waits)    (waits)      (waits)
```

### Design B: the decoupled log (Kafka)
Checkout writes ONE record to the `orders` topic and immediately tells the customer "Done!".
Each service reads from the topic whenever it is ready.

```
Checkout ──(append)──► [ orders log: 0 | 1 | 2 | 3 | 4 ... ]
                              │             │             │
                       Inventory reader  Payment reader  Analytics reader
                       (own bookmark)    (own bookmark)  (own bookmark, slow is fine)
```

## Three problems with Design A
1. **Tight coupling.** Adding a 5th service (e.g. Fraud check) means editing and redeploying
   Checkout. The producer must know about every consumer.
2. **Cascading failure.** If Email hangs, Checkout's worker is stuck waiting. Enough stuck
   workers = Checkout can't serve anyone (thread pool exhausted). A failure in a minor service
   becomes an outage of the main service.
3. **No replay.** If Analytics had a bug last week, Checkout can't re-send last week's orders; they
   were fire-and-forget calls. A log still has them, so you start a reader again from offset 0.

## My prediction vs what actually happened
Predictions (made before running, with no Kafka knowledge, using only the table above):

| Scenario | My prediction | Actual run | Verdict |
|---|---|---|---|
| 1. Normal | sum of all, ~60-70 ms | **71.0 ms** | correct |
| 2. Analytics slow (400 ms) | ~465 ms | **465.9 ms** | correct |
| 3. Email fails (1 s timeout) | over 1 s, then timeout | **1054.6 ms, FAILED** | correct |

### Why the numbers come out like that
- Total time = **sum** of every service's time (they run one after another, not in parallel).
- Scenario 1: 10 + 30 + 5 + 15 = 60 ms ideal. We got 71 ms. The extra ~11 ms is real-world
  overhead: `time.sleep()` always overshoots a little, plus the cost of running Python code.
  (Lesson: measured time is always a bit more than the theoretical sum.)
- Scenario 2: 10 + 30 + **400** + 15 = 455 ms ideal, 465.9 measured. One slow *non-essential*
  service (analytics) made the whole checkout **~6.5x slower** (71 -> 466 ms).
- Scenario 3: 10 + 30 + 5 + **1000** = 1045 ms ideal, 1054.6 measured, and then the order
  **FAILED** with `Email gateway timeout!`. The customer waited over a second and got an
  error because of a *confirmation email*, the least important step. That's a cascading failure.

## Key terms learned (also in GLOSSARY.md)
- **Synchronous / blocking call**: the caller waits for the answer before doing anything else.
- **Asynchronous**: the caller hands off the work and continues without waiting.
- **Coupling**: how much one part of a system must know about, or depend on, another. Tight =
  changing one forces changes in the other.
- **Latency**: how long something takes (here, the customer's wait in milliseconds).
- **Cascading failure**: a failure in one component spreading and taking down others.
- **Fan-out**: one event being delivered to many consumers.
- **Eventual consistency**: with a log, downstream services catch up a moment later rather than
  instantly. Accepted trade-off.

## Commands I ran
```bash
cd ~/Desktop/private/repos/kafka-from-scratch
python3 phases/01-why-kafka-exists/code/direct_coupled_services.py
```
- `cd ...` : move into the course folder so the relative script path resolves.
- `python3 <script>` : run the simulation. It uses `time.sleep()` to fake each service's delay and
  `time.time()` to measure total wall-clock time. No Kafka and no installs needed.
- (Claude ran it with `python3 -I`: "isolated mode", ignores environment/current-dir imports. Safe
  habit for scripts you didn't write; not required.)

Full output:
```
--- 1. Normal Conditions ---
Checkout ORD-101 SUCCEEDED in 71.0ms
--- 2. Slow Downstream Analytics ---
Checkout ORD-102 SUCCEEDED in 465.9ms
--- 3. Downstream Email Failure (Cascading Outage) ---
Checkout ORD-103 FAILED after 1054.6ms with error: Email gateway timeout!
```

## What Kafka does NOT give you here (non-guarantees)
- **No instant consistency.** After Checkout appends, Analytics might read it a second (or an hour)
  later. If the user needs an immediate answer, a log is the wrong tool.
- **Wrong tool for request-reply.** e.g. "is this password correct?" needs an immediate answer
  from one service. Use a normal synchronous call.

## When Kafka-style decoupling fits
High-volume event ingestion, many teams consuming the same data, audit logs, analytics fan-out.

## Still to do (optional exercises from the lesson)
- [ ] **Modify it:** open `direct_coupled_services.py`, add a 5th service (Fraud Scoring) to
      `synchronous_checkout`, and notice you had to edit Checkout itself. That's tight coupling.
- [ ] **Break it:** change `service_email` timeout to 3 seconds and see the whole checkout freeze.
- [ ] **Evidence:** fill in `phases/01-why-kafka-exists/outputs/evidence-template.md`.

## Questions for mastery (with answers)
1. **Why does temporal decoupling let services go down for maintenance without losing events?**
   Because the log stores events durably on disk. A consumer that is offline just stops advancing
   its bookmark (offset). When it comes back it continues from where it stopped and reads
   everything it missed. In the synchronous design, a call made while the service was down is simply
   lost (or fails the checkout).
2. **Why is an append-only log better than a simple in-memory queue for analytics fan-out?**
   - A queue typically *removes* a message once someone takes it, so a second consumer (or a
     replay later) can't read it. A log keeps messages, so unlimited consumers can each read all
     of them independently and replay history.
   - In-memory means a crash loses everything not yet processed; a log is on disk and survives.
3. **What happens to checkout time when one of four services hits a 500 ms DB lock?**
   Checkout takes roughly 500 ms longer for every order, because it waits in line behind that
   service (sum of all delays).

## What comes next
Phase 02: build an append-only log from scratch in ~30 lines of pure Python. That is where
"topic", "append" and "offset" stop being words and become code I wrote.
