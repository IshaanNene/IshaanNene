<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Ishaan Nene. I build distributed systems, then try to break them. Animation: a five-node Raft cluster loses a follower, keeps committing, then catches it up.">
</picture>

[Portfolio](https://ishaannene.github.io/) · [LinkedIn](https://www.linkedin.com/in/ishaan-nene-517247256) · [Email](mailto:ishaannene@gmail.com)

## One missing `fsync`

I wrote a Raft replicated log in Rust, then built a simulator to break it. It found **18 consensus and storage bugs** in my code. The worst one lost data that a node had already promised was safe:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fsync-dark.svg">
  <img src="assets/fsync-light.svg" width="100%" alt="Entry 3401, the last in the old log file, was never flushed. After a crash, recovery stopped at that gap and threw away entries 3402 to 3855.">
</picture>

When a batch of writes crossed into a new log file, my code flushed only the new file. Three checkers noticed something was wrong, thousands of events too late to explain it. The one that found the cause tested the promise itself: whatever a node says is on disk must still be there after a restart.

Sixteen of the 18 are fixed. The two that aren't are written up too. **[Read the bug ledger](https://github.com/IshaanNene/ChronoScope/blob/main/BUGS.md)**

## Merged upstream

In **[Caddy](https://github.com/caddyserver/caddy)**, the web server with automatic HTTPS:

- **Closed a header-check bypass.** Clients could send fields as trailers that the reverse proxy would have refused as headers. [#8599](https://github.com/caddyserver/caddy/pull/8599)
- **Kept long-lived streams alive.** gRPC streams and HTTP tunnels were cut off when the client went quiet, even while it was still receiving data. [#8602](https://github.com/caddyserver/caddy/pull/8602)
- **Made routing deterministic.** Request matchers ran in a random order, so the same config could behave differently after a reload. [#8604](https://github.com/caddyserver/caddy/pull/8604)
- **Stopped one missing feature from failing everything.** Without HTTP/3 support on the network, the whole config was rejected. [#8600](https://github.com/caddyserver/caddy/pull/8600)

Also merged in [Grafana Alloy](https://github.com/grafana/alloy/pull/8084), [Actual Budget](https://github.com/actualbudget/actual/pulls?q=is%3Apr+is%3Amerged+author%3AIshaanNene) and [Nora](https://github.com/solomon2773/nora/pulls?q=is%3Apr+is%3Amerged+author%3AIshaanNene). Approved and waiting to merge in [Apache Pulsar](https://github.com/apache/pulsar/pull/30246) and [Kyverno](https://github.com/kyverno/policies/pull/1801). [All open pull requests](https://github.com/search?q=author%3AIshaanNene+is%3Apr+is%3Aopen+-user%3AIshaanNene&type=pullrequests)

## What I work with

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" width="100%" alt="Go, Rust, Python, TypeScript, Erlang, C, Kafka, PostgreSQL, Redis, ClickHouse, OpenSearch, GraphQL, Kubernetes, Docker, Helm, Terraform, Argo CD, Envoy, Prometheus, Grafana, Jaeger and OpenTelemetry">
</picture>

## Lessons from breaking my own systems

- **A read can corrupt writes.** Raft confirms a safe read with heartbeats, and mine carried the leader's commit position. A follower with an outdated log trusted it and applied entries that were about to be overwritten. [CS-004](https://github.com/IshaanNene/ChronoScope/blob/main/BUGS.md#cs-004--readindex-heartbeats-leak-a-commit-index-to-a-divergent-follower)
- **Adding a server can make a cluster weaker.** Going from three voters to four raises the majority from two to three before the new one can help. Letting it catch up first cut stalled runs from 17 to 5 in 200. [Measurements](https://github.com/IshaanNene/ChronoScope/blob/main/BUGS.md#what-membership-churn-costs-measured)
- **A rate limiter can take down everything it protects.** With Redis gone, every request hung for about 10 seconds, even the health check. A 50 ms limit on that one call brought it down to 62 ms. [Failure tests](https://github.com/IshaanNene/AlekhinesCounter-Gambit/blob/main/load/chaos/RESULTS.md)
- **Floating-point maths breaks replay.** `ln()` gives slightly different answers on different processors, so a failure found on a laptop wouldn't replay in CI. My simulator uses only integers. [Chronoscope](https://github.com/IshaanNene/ChronoScope#layer-1--chrono-sim)
- **Asking Kafka every 5 seconds can give you data almost 10 seconds old.** The client library keeps its own 5-second cache underneath. [Design note](https://github.com/IshaanNene/Kafka-as-a-Service/blob/main/docs/design/0001-cluster-state-engine.md#a-finding-kadmmetadata-is-cached)

## How the systems work

### [Chronoscope](https://github.com/IshaanNene/ChronoScope): a universe that replays

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/arch-chronoscope-dark.svg">
  <img src="assets/arch-chronoscope-light.svg" width="100%" alt="One seed drives a single-threaded scheduler, which controls a simulated network, disk, clocks and processes. The Raft log runs on top, watched by four checkers.">
</picture>

Every source of chance comes from one seed, so any failure can be replayed exactly. 200 test runs, adding up to 87 node-hours, finished in 95 seconds.

### [Meridian](https://github.com/IshaanNene/Jira): an issue tracker that doesn't lose events

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/arch-meridian-dark.svg">
  <img src="assets/arch-meridian-light.svg" width="100%" alt="Requests pass through Envoy to eight Rust services. Each change and its event are saved in one PostgreSQL transaction, then Kafka feeds search, live updates, analytics and notifications.">
</picture>

Twelve Rust services. Each change is saved together with its event, so neither can exist without the other, and PostgreSQL itself keeps customers' data apart. At 1,799 writes a second, 0 of 35,967 failed and all of the roughly 40,000 events arrived.

### [Alekhine's Counter-Gambit](https://github.com/IshaanNene/AlekhinesCounter-Gambit): chess that survives a dead server

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/arch-alekhine-dark.svg">
  <img src="assets/arch-alekhine-light.svg" width="100%" alt="A Go gateway and game service sit in front of Stockfish workers, PostgreSQL and Kafka. Live games run in an Erlang cluster; when a node dies, another resumes the game from a Redis checkpoint.">
</picture>

Each live game is its own Erlang process. An automated test kills the server running a game, and the game carries on elsewhere with both clocks intact. Killing a gateway under load: 526,976 requests served, 0 errors.

### [DebugAssist](https://github.com/IshaanNene/DebugAssist): an agent that has to prove its fix

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/arch-debugassist-dark.svg">
  <img src="assets/arch-debugassist-light.svg" width="100%" alt="A bug report becomes evidence, a root cause, a failing test, the smallest fix and a proof, then passes a policy gate before it becomes a pull request.">
</picture>

It can't open a pull request without a test that fails on the released code. It fixed real open-source bugs correctly in 11 of 15 attempts. It also approved 3 fixes that were wrong, which is why a person still reviews them.

### [KaaS](https://github.com/IshaanNene/Kafka-as-a-Service): Kafka without the guesswork

A command line, terminal UI and web console in one Go binary. Config changes are shown as a diff first, and deletes wait 5 seconds so you can cancel. It's tested against three real Kafka versions, with brokers frozen mid-send.

<sub>Load tests ran on a single laptop: read them as a comparison point, not a capacity claim. Each repository has the method and full results.</sub>

---

Working on storage, streaming or infrastructure? [I'd like to hear about it](mailto:ishaannene@gmail.com).
