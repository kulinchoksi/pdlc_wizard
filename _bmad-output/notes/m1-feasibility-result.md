# M1 feasibility experiment | 2026-12-20

**Owner decision — Development paused before M2.** Retain the standalone launcher. M1 live acceptance remains blocked. A fresh top-level session on an existing server worked locally. It saved about one second with the server already running and made the same inference request. There is no demonstrated reduction in provider demand or evidence that migration would resolve the reported Windows HTTP 429.

## One paired comparison

Followed the [architecture reassessment](m1-architecture-reassessment.md) at `0d60237` within the two-hour allowance. No owner intervention, paid calls, production changes or gate transitions. Windows and the owner's provider session were unavailable. Used the real Linux OpenCode 2.5.1 CLI with the repository's deterministic loopback provider in a temporary profile. The provider returned a fixed fixture. No model judged the work.

Kept the working directory, local model and dummy credential, explicit title, tool-denied primary agent and synthetic M1 review prompt constant. The caller supplied four artifacts, prior inventory, policy and candidate and rubric digests. Ran standalone first and then attached a fresh session to an authenticated local server. Each run used the CLI's JSON stream and stdin. Counted inference requests at the provider.

| Observation | Standalone | Existing server |
|---|---:|---:|
| Local HTTP result | 200 | 200 |
| Inference requests | 1 | 1 |
| Retries | 0 | 0 |
| Advertised tools | 0 | 0 |
| CLI elapsed time | 1.278 s | 0.234 s |

Times exclude permission checks and the shared server's 0.490 s startup. One fixed-order pair cannot establish typical latency or live reliability. The parsed request bodies matched in full, including the OpenCode system instructions and single user message.

## Review boundary

- Three distinct sessions. Both review sessions had no parent. A random private marker remained queued in a separate producer inbox and was absent from both requests and both saved transcripts. The producer never ran an inference. This tests a queued marker only.
- The trusted caller retrieved each session's original assistant response directly. Both completed responses matched the corresponding streamed JSON, candidate and rubric. The same authenticated server could read both sessions through the shared profile. Separate histories alone provide no access control against another trusted client. Keep reviewer credentials and tools out of model reach and keep the producer out of review routing.
- Offline checks rejected five altered copies per route, covering an extra user follow-up, a stale candidate, a stale rubric, a substituted total and incomplete output. These checks used captured values in a temporary harness. They establish detection on these copies only. They do not establish server enforcement or protection against an active client.
- The full automated regression suite passed 74 tests with `python -B -m unittest discover -s tests/pdlc`. Simulated retry diagnostics in that suite are separate from the paired run.

## Investment checkpoint

**Reported by the owner** — The live Windows launcher stopped at the author call with HTTP 429. A manual prompt succeeded separately. The local review comparison cannot establish the cause of the author failure. No live review, safety decision, owner confirmation or usability result was obtained.

## Conditions for resuming M1

Leave 9.1 paused and its evidence untouched. No migration or further troubleshooting is scheduled. Resume only with owner authorization for one Windows [M1 trial](../../pdlc/guides/m1.md) after there is evidence of available capacity on an approved provider through the launcher configuration. Budget at most one run within the remaining [MVP owner allowance](pdlc-mvp-plan.md), capped at 30 minutes total for M1. Confirm remaining time before starting because prior owner time is unknown. Use a separate synthetic case and a fresh, tool-denied reviewer session. Record the first outcome and stop on any blocker, including another HTTP 429, uncertain isolation or a rejected review. Do not retry or switch providers automatically.

**M1 exit criteria** require live independent acceptance, successful denial checks, an explicit owner-confirmed transition for the exact bundle and usable operation without manual routing. M2 still requires separate authorization.
