<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Ishaan Nene. I build distributed systems, then try to break them. Animation: a five-node Raft cluster loses a follower, keeps committing, then catches it up." width="100%"></picture>

<p align="center">
<a href="https://ishaannene.github.io/"><b>Portfolio</b></a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/ishaan-nene-517247256"><b>LinkedIn</b></a> &nbsp;·&nbsp;
<a href="mailto:ishaannene@gmail.com"><b>Email</b></a> &nbsp;·&nbsp;
<a href="https://leetcode.com/ishaannene">LeetCode</a> &nbsp;·&nbsp;
<a href="https://www.hackerrank.com/ishaannene">HackerRank</a> &nbsp;·&nbsp;
<a href="https://www.kaggle.com/ishaannene28028">Kaggle</a> &nbsp;·&nbsp;
<a href="https://www.instagram.com/ishaannene_">Instagram</a>
</p>

## Selected systems

<table>
<tr>
<td width="50%"><a href="https://github.com/IshaanNene/ChronoScope"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/chronoscope-dark.svg"><img src="assets/chronoscope-light.svg" alt="Chronoscope: a Raft log inside a deterministic simulator. 18 bugs found, 16 fixed." width="100%"></picture></a></td>
<td width="50%"><a href="https://github.com/IshaanNene/Jira"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/meridian-dark.svg"><img src="assets/meridian-light.svg" alt="Meridian: a multi-tenant Jira-style tracker built from 12 Rust services." width="100%"></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/IshaanNene/Kafka-as-a-Service"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/kaas-dark.svg"><img src="assets/kaas-light.svg" alt="KaaS: a CLI, terminal UI and console for Kafka, in one Go binary." width="100%"></picture></a></td>
<td width="50%"><a href="https://github.com/IshaanNene/AlekhinesCounter-Gambit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/alekhine-dark.svg"><img src="assets/alekhine-light.svg" alt="Alekhine's Counter-Gambit: a distributed chess platform on Kubernetes." width="100%"></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/IshaanNene/DebugAssist"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/debugassist-dark.svg"><img src="assets/debugassist-light.svg" alt="DebugAssist: turns a crash report into a tested pull request." width="100%"></picture></a></td>
<td width="50%"><a href="https://github.com/IshaanNene/StreamOps"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/streamops-dark.svg"><img src="assets/streamops-light.svg" alt="StreamOps: draw a Kafka pipeline and run it on Flink. In progress." width="100%"></picture></a></td>
</tr>
</table>

## Decisions I'd defend in a design review

| Problem | What I chose | What it costs |
|---|---|---|
| A consensus bug that shows up once in 200 runs | Put the network, disk, clocks and threads behind traits, driven by one seed, so [any failure replays exactly](https://github.com/IshaanNene/ChronoScope) | The log can never touch a real socket or clock directly |
| A database write and its event must not disagree | [Transactional outbox](https://github.com/IshaanNene/Jira#architecture), then Kafka | Search and analytics are eventually consistent |
| One forgotten `WHERE` clause leaks another tenant's data | Postgres [row-level security](https://github.com/IshaanNene/Jira#security-model), underneath the application code | Every query needs the tenant set first |
| A sink fails halfway through a copy | [Acknowledge the source](https://github.com/IshaanNene/Kafka-as-a-Service) only after every sink has written | At-least-once delivery, so duplicates are possible |
| An AI agent that can open PRs and roll back flags | [Code picks the next step](https://github.com/IshaanNene/DebugAssist), and a policy gate checks every write | Less flexible than a free-running agent |

<details>
<summary><b>The bug I learned the most from: one missing <code>fsync</code></b></summary>
<br>

My write-ahead log splits into segments. Its durability barrier synced only the **active** segment, so when a batch crossed into a new one, the entries left in the old segment were still in the page cache. The node reported them as durable anyway, and they counted toward a quorum.

After a crash, 455 entries were gone and a committed entry was overwritten. It surfaced thousands of events later, as two replicas that disagreed.

The simulator had already hit it under two other names, CS-009 and CS-012, before I found the shared cause. Both seeds are now regression tests. [Read the full bug ledger](https://github.com/IshaanNene/ChronoScope/blob/main/BUGS.md), including the two that are still open.

</details>

## Activity

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg"><img src="assets/activity-light.svg" alt="Weekly GitHub contributions over the last 12 months" width="100%"></picture>

<sub>Performance figures come from each project's own load tests. The graphics are generated by <a href="scripts">scripts</a> in this repo, and the activity card refreshes daily.</sub>

Off the keyboard, I play guitar.
