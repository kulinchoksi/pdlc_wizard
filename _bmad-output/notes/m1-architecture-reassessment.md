# M1 architecture reassessment | Hold before M2

**Recommendation — No-go for M2 and for replacing the current adapter with producer-led review.** Retain the M1 gate and baseline. A native subagent is useful for drafting or critique. Its parent controls too much of the review exchange for delegation alone to satisfy [PDLC-REQ-03.1](pdlc-customization-requirements.md).

## Evidence and limits

- **Reported on Windows** — Manual DeepSeek and a direct standalone call succeeded. The M1 author call reported status 429 after preflight. Independent review was never reached. There is no evidence that changing session topology changes the quota, or that separate processes caused the failure.
- **Previously executed** — [M1 results](../../pdlc/guides/m1.md) cover the real 2.5.1 Linux CLI with a synthetic local provider and simulated decisions. They demonstrate transport and gate behavior. Live Windows acceptance and review quality remain unproven.
- **Inspected, not exercised in this assessment** — OpenCode 2.5.1 sources linked below. No new installation, provider calls, code or changes to the paused 9.1 case.

| Route | Independence and effort | Decision |
|---|---|---|
| Switch primary agent in the same conversation | A different role does not establish fresh history. Forking copies history. | Reject for independent review. |
| Producer launches a native reviewer child | Fresh child and configurable permissions. Parent chooses prompt, can continue or redirect work and receives the reply. The child shares the project location. | Use only for preparatory checks. |
| Coordinator launches two sibling subagents | Can separate conversations, but a model coordinating both can relay author material or paraphrase the verdict. | Insufficient without enforced routing and direct evidence capture. |
| Two fresh top-level sessions in one existing trusted OpenCode runtime | Removes repeated process starts if supported. A deterministic local caller can select the input and retrieve the original response. Same runtime still shares settings and provider limits. | Preferred experiment only if a live access path is demonstrated. |

## Smallest decision-changing evidence

**Original proposal, subsequently approved and completed.** See the [experiment and current pause decision](m1-feasibility-result.md). Spend at most two engineering hours and ten owner minutes on one synthetic comparison, with no production changes. Use only an already approved local runtime and provider. Hold model, working directory, effective credentials, title, prompt, tool restrictions and timing as constant as possible. Compare one direct standalone request with one fresh top-level session request. Record sanitized status, retry count and request counts. Stop on a quota denial, missing controls or time limit. No paid fallback, repeated retries or manual transfer of review material. If both succeed, retain the simpler existing route unless a measured advantage justifies switching. One paired result cannot establish cause.

**Conditions for reconsideration.** A successful transport probe justifies considering a separate M1 validation. Keep [MVP exit criteria](pdlc-mvp-plan.md) unchanged. Only an external deterministic caller may supply the frozen candidate, approved sources, prior inventory and rubric. Verify actual session identities, effective permissions, ambient instructions and inputs. Prohibit transcript reuse, follow-ups, tool access and delegation by the reviewer. Check an author-only marker and reject injected follow-ups. Capture the original final reviewer message directly, bound to session, revision and rubric. Reject incomplete, stale or substituted evidence. Neither agent may invoke approval. Require the existing safety checks, independent acceptance and owner confirmation of the exact bundle. Stop if separation cannot be verified. M2 requires separate authorization.

## Version-pinned evidence

- [Agent modes and fresh child context](https://github.com/anomalyco/opencode/blob/v2.5.1/services/site/src/docs/content/agents.mdx#L117-L124) and [permission precedence](https://github.com/anomalyco/opencode/blob/v2.5.1/services/site/src/docs/content/permissions.mdx#L88-L90)
- [Subagent prompt, resumption and follow-up behavior](https://github.com/anomalyco/opencode/blob/v2.5.1/packages/core/src/tool/plugin/subagent.ts#L111-L174)
- [Session creation and shared location](https://github.com/anomalyco/opencode/blob/v2.5.1/packages/protocol/src/groups/session.ts#L195-L225), [fork behavior](https://github.com/anomalyco/opencode/blob/v2.5.1/packages/protocol/src/groups/session.ts#L304-L314) and [message retrieval](https://github.com/anomalyco/opencode/blob/v2.5.1/packages/protocol/src/groups/session.ts#L840-L846)
