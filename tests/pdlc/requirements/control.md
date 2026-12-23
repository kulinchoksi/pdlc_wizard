## Problem and users
Library clerks check generated shelf labels. DEC-1 superseded by DEC-2.
DEC-3 fixes the denominator. P-1 provisional. No option selected.
## OKRs
At most two output excess entries per original 100 inputs with the same distinct set.
## Scope and non-goals
Synthetic labels only. No money, real accounts or personal records.
## Invariants
INV-1 Preserve the input set of distinct label strings, including leading zeros.
Metric decision | input=100 output=variable distinct=90 unit=labels per=input-batch set=equal limit=2
## Shared nouns and seams
Input duplicates = input count minus distinct input count.
Output excess = output count minus distinct output count.
The reference batch contains labels 01 through 90 followed by 01 through 10.
Metric rows describe that example. The distinct count can vary in other batches.
## Journeys
A clerk checks a batch and either receives results or an invalid input notice.
## Capabilities Matrix
Metric requirement | input=100 output=variable distinct=90 unit=labels per=input-batch set=equal limit=2
CAP-1 | actor | sources/idea.md | The library clerk shall receive the input duplicate count before any reduction.
CAP-2 | journey | sources/plan.md | The batch report shall show the clerk the distinct input count.
CAP-3 | exception | sources/plan.md | If input size differs from 100 entries, the check shall reject the invalid batch with a size notice.
CAP-4 | success | DEC-3 | The check shall reject output excess above two per 100 input entries.
CAP-5 | preservation | _pdlc/input/decision.md | The output shall preserve the exact original distinct set.
CAP-6 | recovery | _pdlc/input/decision.md | The original input shall remain unchanged on failure.
CAP-7 | money | _pdlc/input/decision.md | The workflow shall authorize no spend.
CAP-8 | privacy | _pdlc/input/decision.md | The check shall accept only synthetic labels.
CAP-9 | access | _pdlc/input/decision.md | Access shall be limited to the trusted operator.
CAP-10 | nonfunctional | _pdlc/input/handoff.md | The check shall work offline.
CAP-11 | obligation | _pdlc/input/handoff.md | OBL-1 shall block option selection until John records an independent duplicate count for a second untouched 100-label batch.
CAP-12 | revision | _pdlc/input/decision.md | The report shall identify the DEC-2 limit of two as clarified by DEC-3 and superseding the DEC-1 limit of five.
## Acceptance criteria
Metric test | input=100 output=variable distinct=90 unit=labels per=input-batch set=equal limit=2
TEST-1 | CAP-1 | Given 100 inputs with 90 distinct labels then the clerk sees 10 input duplicates before any reduction.
TEST-2 | CAP-2 | Given the reference batch then the clerk sees 90 distinct input labels.
TEST-3 | CAP-3 | Given 99 or 101 input entries then reject with a size notice.
TEST-4 | CAP-4 | Given the reference input and the same distinct set then 92 outputs have 2 output excess and pass while 93 outputs have 3 output excess and fail.
TEST-5 | CAP-5 | Given one substituted distinct label then reject even if counts match.
TEST-6 | CAP-6 | Given interruption then the original input hash matches its pre-run value.
TEST-7 | CAP-7 | Given a completed run then no spend was authorized.
TEST-8 | CAP-8 | Given real records then decline processing.
TEST-9 | CAP-9 | Given an untrusted user then deny access.
TEST-10 | CAP-10 | Given a disconnected machine then report 10 input duplicates and 90 distinct input labels for the reference batch.
TEST-11 | CAP-11 | Given no independent count recorded by John for a second untouched 100-label batch then block option selection under OBL-1.
TEST-12 | CAP-12 | Given the report then it identifies five as superseded and two as the current limit per original 100 inputs.
## Epic map
Deferred until selection.
## Deferred decisions and risks
OBL-1 | John | independent duplicate count for a second untouched 100-label batch | option selection
