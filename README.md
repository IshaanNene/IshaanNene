# Ishaan Nene

I build distributed systems, and the tools that find out where they break. Mostly Go and Rust.

[Portfolio](https://ishaannene.github.io/) · [LinkedIn](https://www.linkedin.com/in/ishaan-nene-517247256) · [Email](mailto:ishaannene@gmail.com)

## One missing `fsync`

I wrote a Raft replicated log in Rust, then built a deterministic simulator to break it. It crashes nodes, tears disk writes and splits the network, and any failure replays exactly from its seed. It has found **18 consensus and storage bugs** in my code.

The worst one lost data. When a batch of writes crossed into a new log file, my code flushed only the new file, then reported the whole batch as safely on disk. After a crash, a node came back without 455 entries it had already acknowledged, and the cluster overwrote a committed write.

Three checkers caught the symptom, thousands of events too late to explain it. A fourth found the cause by testing the promise itself: whatever a node says is on disk must still be there after a restart.

Sixteen of the bugs are fixed. The two that aren't are written up too.

**[Read the bug ledger](https://github.com/IshaanNene/ChronoScope/blob/main/BUGS.md)** · [Chronoscope source](https://github.com/IshaanNene/ChronoScope)

## Merged upstream

**[Caddy](https://github.com/caddyserver/caddy)**, the web server with automatic HTTPS:

- **Closed a header-check bypass.** Clients could send fields as trailers that the reverse proxy would have refused as headers. [#8599](https://github.com/caddyserver/caddy/pull/8599)
- **Kept long-lived streams alive.** gRPC streams and HTTP tunnels were cut off when the client went quiet, even while it was still receiving data. [#8602](https://github.com/caddyserver/caddy/pull/8602)
- **Made routing deterministic.** Request matchers ran in a random order, so the same config could behave differently after a reload. [#8604](https://github.com/caddyserver/caddy/pull/8604)
- **Stopped one missing feature from failing everything.** Without HTTP/3 support on the network, the whole config was rejected. [#8600](https://github.com/caddyserver/caddy/pull/8600)

Also merged in [Grafana Alloy](https://github.com/grafana/alloy/pull/8084), [Actual Budget](https://github.com/actualbudget/actual/pulls?q=is%3Apr+is%3Amerged+author%3AIshaanNene) and [Nora](https://github.com/solomon2773/nora/pulls?q=is%3Apr+is%3Amerged+author%3AIshaanNene). Approved and waiting to merge in [Apache Pulsar](https://github.com/apache/pulsar/pull/30246) and [Kyverno](https://github.com/kyverno/policies/pull/1801). [All open pull requests](https://github.com/search?q=author%3AIshaanNene+is%3Apr+is%3Aopen+-user%3AIshaanNene&type=pullrequests)

## Systems I've built

| | The hard part | What testing showed |
|---|---|---|
| **[Meridian](https://github.com/IshaanNene/Jira)**<br>Issue tracker for many companies at once, as 12 Rust services | Each change and its event are saved in one transaction, so neither exists without the other. Postgres itself keeps customers' data apart. | 1,799 writes/s with 0 of 35,967 failed, and all ~40,000 events delivered |
| **[Alekhine's Counter-Gambit](https://github.com/IshaanNene/AlekhinesCounter-Gambit)**<br>Live chess platform in Go and Erlang | When a server dies mid-game, the game moves to another one with its clock intact. | An automated test kills the server mid-game; moves take 15 ms at p95 |
| **[DebugAssist](https://github.com/IshaanNene/DebugAssist)**<br>Agent that turns a bug report into a pull request | It can't open a pull request without a test that fails on the released code. | Correct fix in 11 of 15 attempts on real open-source bugs; 3 of the 14 fixes it approved were wrong |
| **[KaaS](https://github.com/IshaanNene/Kafka-as-a-Service)**<br>Command line, terminal UI and web console for Kafka, in one Go binary | Config changes to a live cluster are shown as a diff first, and deletes wait 5 seconds so you can cancel. | Runs against three real Kafka versions, with brokers frozen mid-send |

Load tests ran on a single laptop, so read them as a comparison point, not a capacity claim. Each repository has the method and the full results.

---

Working on storage, streaming or infrastructure? [I'd like to hear about it](mailto:ishaannene@gmail.com).
