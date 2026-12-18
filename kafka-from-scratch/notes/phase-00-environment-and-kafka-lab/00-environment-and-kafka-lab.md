# Phase 00: Environment and Kafka Lab

Date: 2026-12-14 · Status: done · Course file: `phases/00-environment-and-kafka-lab/docs/en.md`

## The big idea in one paragraph
Kafka sounds mysterious, but physically it is just **one ordinary program** (a Java process)
that **listens on a network port** (9092) and **writes bytes to files on disk**. Anything that
talks to it (my Python scripts, other services) is just a client connecting to that port, the same
way a web browser connects to a website on port 443. This phase is about setting up a local Kafka
and proving I can reach it, so later phases aren't blocked by "why can't I connect?"

## What I had to understand first (no prior knowledge)

### What is Kafka at all?
A system for passing messages between programs, where messages are kept in an **ordered,
append-only log** on disk. Producers add to the end; consumers read from wherever they like and
remember their own position (offset). Reading doesn't delete. This is different from a normal
queue, where a message disappears once it's read. (Full motivation comes in Phase 01.)

### What is KRaft, and why does it matter here?
A Kafka cluster needs some component to keep track of cluster-wide facts (which topics exist, which
broker is in charge of which data). Older Kafka used a separate program, **ZooKeeper**, for that.
Modern Kafka does it itself using **KRaft** (Raft is an algorithm that lets several servers vote
and agree). Result: fewer moving parts. In our lab there is **one** process playing both roles:
broker (stores data) and controller (keeps metadata).

### What is Docker doing here?
Instead of installing Java and Kafka on my Mac, `make up` starts a **container**: a sealed,
isolated mini-computer with Kafka inside. Docker **maps** my Mac's `localhost:9092` to the
container's port 9092, so my Python scripts reach Kafka as if it were local.

```
My Mac                                   Docker container "kafka-lab-single"
┌──────────────────────┐                ┌──────────────────────────────────┐
│ Python script        │  TCP :9092     │ java ... kafka.Kafka  (the JVM)  │
│ (kafka-python client)│ ─────────────► │  ├ 9092  client traffic          │
└──────────────────────┘  port mapping  │  ├ 9093  internal KRaft voting   │
                                        │  └ disk: the log files           │
                                        └──────────────────────────────────┘
```

## What I ran, and what it meant

**1. `make up`**: started the container. Its last line was
`Kafka broker is online and healthy on port 9092!` (the script waited until the broker was ready).

**2. First `verify_lab.py` attempt: two failures, both useful**
- First, Docker Desktop was closed: `Cannot connect to the Docker daemon`. *Meaning:* Docker
  itself must be running before any container can start.
- Second, after Kafka was up: `No module named 'kafka'`. *Meaning:* the Python library that
  speaks the Kafka protocol wasn't installed. Fixed with a venv + `pip install -r requirements.txt`.

**3. Successful verify**
```
[OK] Successfully established TCP handshake with localhost:9092
[OK] Cluster connection successful!
     Cluster ID: 4L622nShTUiBenA3heAaGw
     Controller ID: 1
     Active Brokers: 1
```
- *TCP handshake OK* = the port is open and something is listening.
- *Cluster connection OK* = beyond the port, the process actually speaks Kafka and answered a
  metadata request ("tell me about the cluster").
- *Controller ID 1 / Active Brokers 1* = a one-broker cluster where broker #1 is also the controller.

**4. Looking inside the container** (`docker exec kafka-lab-single ps aux`) showed PID 1 is
`/opt/java/openjdk/bin/java -Xmx1G ... kafka.Kafka`: literally a Java program using up to 1 GB of
memory. Nothing magical.

**5. Break it:** `docker stop kafka-lab-single`, then verify again:
`[FAIL] Could not connect to localhost:9092: [Errno 61] Connection refused`.
*Meaning:* nobody is listening on the port. When I see this error in future, first question: is
the broker running?

**6. Recover it:** `docker start kafka-lab-single`, wait ~12 s, verify again: all OK, **same Cluster
ID** (`4L622n...`). *Meaning:* Kafka's identity and data live on disk and survive a restart.

## Follow-up: what does the cluster-wide "map" (metadata) actually track?
Question I asked: "we need a component to track cluster-wide facts; what does it track?"

Answer: the **cluster metadata**:
| Fact | Plain-words example |
|---|---|
| Which brokers exist / are alive | "Broker 1 is up at localhost:9092" |
| Which topics exist | "Topic `lab-orders` exists" |
| How each topic is split (partitions) | "`lab-orders` has N partitions" |
| Who is leader of each partition | "Broker 2 handles all writes for partition 0" |
| Which replica copies are up to date | "Brokers 2 and 3 are in sync; 1 is behind" |
| Configs and permissions | "`lab-orders` keeps data for 7 days" |

It is *not* the messages, only the map of where things are, so it's small.
KRaft stores it as a small internal log of changes, voted on by a **quorum** of controllers
(majority rule). Old Kafka kept it in ZooKeeper, a second system to run.

Output from my lab (`kafka-metadata-quorum.sh describe --status`):
```
ClusterId:       4L622nShTUiBenA3heAaGw   same identity as before
LeaderId:        1                        broker 1 is the controller
LeaderEpoch:     3                        term number; bumps when leadership is re-established (our restarts)
HighWatermark:   2761                     2,761 metadata changes safely recorded
CurrentVoters:   [1]                      single voter; production uses 3
```
The topic `lab-orders` already existed because the lab's start script creates it.
Deep dive later: Phase 24 (kraft-and-cluster-metadata).

### Commands to try myself (with a breakdown of every part)

**How every command below is built.** They all share the same front part:

```
docker exec kafka-lab-single  /opt/kafka/bin/<tool>.sh  --bootstrap-server localhost:9092  <what to do>
└─────────┬─────────────────┘ └─────────────┬─────────┘ └───────────────┬───────────────┘ └────┬─────┘
 "run a command inside the     "which Kafka admin tool"   "where is the broker? (the door       "the specific
  container named ..."                                      I first knock on)"                  request"
```

- `docker exec kafka-lab-single ...`: Kafka's tools live *inside* the container, not on my Mac.
  `docker exec <container> <command>` runs one command inside a running container and prints the
  result in my terminal. `kafka-lab-single` is the container's name (see `docker ps`).
- `/opt/kafka/bin/`: the folder inside the container that holds Kafka's command-line tools. Each
  `.sh` file is one tool (`kafka-topics.sh`, `kafka-metadata-quorum.sh`, ...).
- `--bootstrap-server localhost:9092`: "start by connecting to this broker." It is called
  *bootstrap* because the tool only needs one working address to begin; it then asks that broker
  for the full cluster map (metadata) and learns about all the other brokers. Inside the
  container, `localhost:9092` is the broker itself.

**1. Look at the metadata quorum's health**
```bash
docker exec kafka-lab-single /opt/kafka/bin/kafka-metadata-quorum.sh --bootstrap-server localhost:9092 describe --status
```
- `kafka-metadata-quorum.sh`: the tool that inspects the KRaft voting group (the controllers).
- `describe`: "show me details" (a read-only action; changes nothing).
- `--status`: "...about the quorum's current state" (leader, term, who votes).
- *Expect:* the block with `ClusterId`, `LeaderId`, `LeaderEpoch`, `HighWatermark`,
  `CurrentVoters` explained above. Write down `HighWatermark`.

**2. List all topics**
```bash
docker exec kafka-lab-single /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --list
```
- `kafka-topics.sh`: the tool for managing topics (create, list, describe, delete).
- `--list`: print just the topic names, one per line.
- *Expect:* at least `lab-orders`.

**3. See the details of one topic**
```bash
docker exec kafka-lab-single /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --describe --topic lab-orders
```
- `--describe`: show the detailed facts about a topic (this is the metadata map in action).
- `--topic lab-orders`: "only for this topic."
- *Expect:* a line with `PartitionCount` (how many slices), `ReplicationFactor` (how many
  copies), then one line per partition showing `Leader` (which broker is in charge) and `Replicas`/`Isr`
  (which brokers hold up-to-date copies). Partitions, leaders, replicas and ISR are explained in later
  phases; for now just notice that this output *is* the "who leads what" map.

**4. Create a topic (this CHANGES the metadata)**
```bash
docker exec kafka-lab-single /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic my-first-topic
```
- `--create`: make a new topic. The broker records "topic created" in the metadata log.
- `--topic my-first-topic`: the name I'm choosing (any name; letters, digits, `.`, `_`, `-`).
- No partition/replication flags given, so the broker's defaults are used (a single-broker lab
  can only have 1 copy anyway).
- *Expect:* `Created topic my-first-topic.`

**5. Run command 1 again** and compare `HighWatermark` with the value I wrote down. It should be
higher, because creating a topic is one (or more) new entries in the metadata log. This proves
the metadata really is a log that grows with every cluster change.

**Clean up (optional):** delete the practice topic so the lab stays tidy
```bash
docker exec kafka-lab-single /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --delete --topic my-first-topic
```
- `--delete`: removes the topic *and its stored messages*. Fine for practice topics; be careful in
  real clusters.

**My results (fill in after running):**
- HighWatermark before: ____ after creating: ____
- What `--describe` showed for `lab-orders` (PartitionCount / ReplicationFactor / Leader): ____

## Mistakes and confusions
- I didn't know what Kafka was before starting, so the prediction step was skipped. Concepts get
  taught first, predictions later.
- "Port open" is not the same as "Kafka ready": the course's non-guarantee: an open port doesn't
  prove the KRaft quorum is healthy enough to accept writes. (That's why the start script
  waits for a *healthy* status, not just an open port.)

## Not done yet (optional exercise from the lesson)
- **Modify it:** change `advertised.listeners` in `docker-compose.yml` to a wrong address and
  watch clients connect-then-fail. Worth doing once to truly understand the next question.

## Questions for mastery (with answers)
1. **Why separate `listeners` and `advertised.listeners`?**
   `listeners` is the network interface/port the broker binds to. `advertised.listeners` is the
   address the broker tells clients to use for all *subsequent* connections. They differ whenever
   the address the broker sees itself at (inside the container) differs from the address clients
   can reach (localhost on my Mac). Mismatch = clients reach the first door, get told a wrong
   address, and then fail.
2. **What does port 9093 do?**
   It's the internal KRaft controller port, used by the Raft voting/metadata quorum. Clients
   never use it; 9092 is for clients.
3. **What process runs in KRaft mode?**
   One JVM running `kafka.Kafka`; no ZooKeeper.
4. **How does my Mac reach a broker in a container?**
   Docker port mapping `localhost:9092 -> container:9092`, plus the broker advertising an address
   the Mac can reach.

## What comes next
Phase 01, *why Kafka exists*: run `phases/01-why-kafka-exists/code/direct_coupled_services.py`
and watch what goes wrong when services call each other directly. That's the problem Kafka solves.
