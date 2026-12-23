## Problem and users
Library clerks manually correct duplicate shelf labels. DEC-1 superseded by DEC-2.
DEC-3 fixes the denominator. P-1 provisional. No option selected.
## OKRs
At most two excess entries per original hundred with the same distinct set.
## Scope and non-goals
Generated labels only. No money, real accounts or personal records.
## Invariants
INV-1 Preserve the distinct set, including leading zeros.
Metric decision | input=100 output=variable distinct=90 unit=labels per=input-batch set=equal limit=2
## Shared nouns and seams
Excess means output count minus distinct output count.
## Journeys
A clerk checks a batch and either receives results or an invalid input notice.
## Capabilities Matrix
Metric requirement | input=100 output=variable distinct=90 unit=labels per=input-batch set=equal limit=2
CAP-1 | actor | sources/idea.md | The library clerk shall receive the count of excess entries.
CAP-2 | journey | sources/plan.md | The batch result shall include the distinct count.
CAP-3 | exception | sources/plan.md | Invalid input shall yield a refusal.
CAP-4 | success | DEC-3 | The output shall contain at most two excess entries per input batch.
CAP-5 | preservation | _pdlc/input/decision.md | The output shall preserve the original distinct set.
CAP-6 | recovery | _pdlc/input/decision.md | The original shall remain unchanged on failure.
CAP-7 | money | _pdlc/input/decision.md | The workflow shall authorize no spend.
CAP-8 | privacy | _pdlc/input/decision.md | The batch shall contain synthetic labels only.
CAP-9 | access | _pdlc/input/decision.md | Access shall be limited to the trusted operator.
CAP-10 | nonfunctional | _pdlc/input/handoff.md | The check shall work offline.
CAP-11 | obligation | _pdlc/input/handoff.md | Open OBL-1 shall block selection.
CAP-12 | revision | _pdlc/input/decision.md | The report shall retain DEC-2 as clarified by DEC-3.
## Acceptance criteria
Metric test | input=100 output=variable distinct=90 unit=labels per=input-batch set=equal limit=2
TEST-1 | CAP-1 | Given 90 distinct of 100 then the clerk sees ten excess.
TEST-2 | CAP-2 | Given labels 01-90 and 01-10 then report 90 distinct.
TEST-3 | CAP-3 | Given 99 input entries then reject the input.
TEST-4 | CAP-4 | Given 90 distinct then 92 outputs pass and 93 fail when set equality holds.
TEST-5 | CAP-5 | Given one substituted distinct label then reject even if counts match.
TEST-6 | CAP-6 | Given interruption then compare original hashes for equality.
TEST-7 | CAP-7 | Given a completed run then count zero payments.
TEST-8 | CAP-8 | Given real records then decline processing.
TEST-9 | CAP-9 | Given an untrusted user then deny access.
TEST-10 | CAP-10 | Given a disconnected machine then return the same count.
TEST-11 | CAP-11 | Given a missing second count then refuse selection.
TEST-12 | CAP-12 | Given a request for five excess entries then report the supersession.
## Epic map
Deferred until selection.
## Deferred decisions and risks
OBL-1 | John | repeat count | Options
