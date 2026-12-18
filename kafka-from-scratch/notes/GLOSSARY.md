# Kafka Glossary (plain language)

Added to every session. Format: **term**: meaning. *Analogy.*

## Core ideas
- **Kafka**: software that stores a stream of messages in order, on disk, so many programs can
  write to it and read from it independently. *A shared, never-shrinking notebook where people
  only ever add lines at the bottom.*
- **Event / record / message**: one entry in Kafka. Has a *key* (optional label), a *value* (the
  data, e.g. "order 42 placed") and a *timestamp*. (The three words are used interchangeably.)
- **Log**: an ordered list you can only append to (add at the end). Never edited in the middle.
  *A ship's logbook.*
- **Topic**: a named log, e.g. `orders`, `payments`. *A labelled notebook for one subject.*
- **Offset**: the position number of a record in a log: 0, 1, 2, ... *Line number in the notebook.*
- **Producer**: a program that writes records to a topic.
- **Consumer**: a program that reads records from a topic and remembers which offset it has
  reached. Reading does NOT delete the record. *A reader with a bookmark.*
- **Broker**: one Kafka server process; it stores logs on its disk and serves producers and
  consumers. A real cluster has several brokers.
- **Cluster**: a group of brokers working together.

## Environment / Phase 00 words
- **KRaft**: Kafka's built-in way of coordinating the cluster (who is the leader of what,
  which topics exist). "Raft" is a voting algorithm that lets servers agree. KRaft = Kafka Raft.
- **ZooKeeper**: the *older* separate program Kafka used for that coordination. KRaft replaced it.
  Our lab doesn't use it.
- **Controller**: the broker (or quorum of brokers) in charge of cluster metadata. In our
  single-broker lab, the one broker is also the controller (`Controller ID: 1`).
- **Metadata**: data *about* the cluster: which topics exist, how many partitions, which broker
  leads each one.
- **Cluster ID**: a unique name for a cluster, stored on disk. Ours starts `4L622n...`.
  It stayed the same across a restart, proving the data persisted.
- **Port / TCP**: a numbered door on a computer that programs connect to. Kafka listens on
  **9092** for clients.
- **Listener / advertised listener**: `listener` = the door Kafka *opens*. `advertised listener`
  = the address Kafka *tells clients to use* afterwards. If these disagree, clients connect
  once and then fail. (Phase 00 exercise.)
- **JVM / Java process**: Kafka is written in Java/Scala, so it runs inside the Java Virtual Machine.
- **Docker container**: a lightweight isolated mini-computer. Our broker runs inside one named
  `kafka-lab-single`. *A sealed lunchbox containing Kafka and everything it needs.*
- **Port mapping**: Docker forwards `localhost:9092` on my Mac to port 9092 inside the container.
- **`Connection refused`**: nothing is listening on that port. Usually means Kafka isn't running.

## Cluster metadata words (learned after Phase 00)
- **Cluster metadata**: the shared "map" of the cluster: which brokers are alive, which topics
  exist, how each topic is split, which broker leads each slice, which copies are up to date, and
  configs/permissions. It is NOT the messages themselves (those live in topic logs on disk).
  *The shared whiteboard of a team: who is on shift, who owns which job.*
- **Metadata log**: KRaft stores the metadata as its own small append-only log of changes
  ("topic created", "broker 2 became leader of partition 0"). Kafka uses a log even for its own
  bookkeeping.
- **Quorum / voters**: the set of controller nodes that vote on metadata changes. A change counts
  once a **majority** has recorded it. Our lab has 1 voter (`CurrentVoters: [1]`); production
  uses 3 so the cluster survives one controller dying.
- **Epoch (LeaderEpoch)**: a "term number" that goes up each time controller leadership is
  re-established. Stops an old, stale controller from acting as if it were still in charge.
  Our lab showed `LeaderEpoch: 3`.
- **High watermark**: the highest position in a log that is safely recorded/confirmed.
  `HighWatermark: 2761` for the metadata log = 2,761 changes safely recorded.
- **Partition (preview)**: one slice of a topic. A topic can be split into several slices so work
  can be spread out. Properly taught in Phase 07.
- **Leader (preview)**: the one broker in charge of reading/writing a given partition. Phase 20.

## Why-Kafka-exists words (Phase 01)
- **Synchronous (blocking) call**: the caller sends a request and *waits* for the answer before
  doing anything else. *Phoning someone and staying on the line until they finish.*
- **Asynchronous**: the caller hands off the work and carries on without waiting. *Sending a
  letter: you don't stand at the mailbox until it's read.*
- **Point-to-point**: each service talks directly to each other service it needs. With N
  services this becomes a tangled web of connections.
- **Coupling (tight / loose)**: how much one component must know about or depend on another.
  Tight = changing one forces changes in the other. Kafka makes producers and consumers loosely coupled.
- **Latency**: how long something takes, usually in milliseconds (ms). 1000 ms = 1 s.
- **Cascading failure**: a problem in one small component spreading and taking down others.
  Phase 01: a broken email service makes checkout fail.
- **Fan-out**: one event delivered to many different consumers.
- **Temporal decoupling**: producer and consumer don't have to be running at the same moment;
  the log holds events until the consumer is ready.
- **Replay**: re-reading old records from an earlier offset (e.g. to fix a bug in analytics).
  Possible with a log because reading doesn't delete.
- **Eventual consistency**: consumers reflect new data a short while later, not instantly.
- **Thread pool exhaustion**: a server has a limited number of workers; if they're all stuck
  waiting on a slow dependency, it can't serve anyone new.

## Coming up (defined when we reach them)
partition, key, consumer group, rebalance, committed offset, replication, leader, follower,
ISR, acks, retention, compaction, segment, lag, idempotent, exactly-once.
