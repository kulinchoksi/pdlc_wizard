# B1 | Discovery handoff results

**B1 accepted by the owner.** The Windows readback supports continuity across roles. The [implementation plan](pdlc-bmad-manual-plan.md) conditions B2 on B1 acceptance. B3 remains out of scope.

## Evidence and limits

- **Automated.** The suite at `91fbf06` passed 90 tests in the implementation run. Tests covered self-review, attempted agent approval, stale confirmation, modified evidence, interruption, recovery and intake. See [B1 tests](../../tests/pdlc/test_b1.py). The known BMad release was exercised. Future versions remain unverified.
- **Reported Windows trial.** The owner's synthetic library-label transcript shows Mary prepared a plan and a final Opportunity, the owner submitted, and the operator entered OBSERVED. The reviewer returned 95.50/100, four safety passes and no open findings. Session independence rests on that observation.
- **First stop and correction.** At `40926ee` the gate blocked the problem/users citation to the native Opportunity. The fix at `91fbf06` accepts its exact frozen key for B1 dimension scores. [Recovery](../../pdlc/guides/b1.md) preserves the original event, requires unchanged evidence and a new owner decision. Record this intervention when assessing usability.
- **Reported restart.** John reported a successful read-only retrieval of six sources for bundle `581f19217807` (prefix). The bridge requires approved Discovery. The transcript shows no repeated settled questions or PRD edits. Requirements approval remained false. The owner confirmed clean completion. The Windows record was not independently inspected.

## What survived the switch

DEC-1 allowed five excess labels per 100. DEC-2 superseded it with two because five still required excessive manual correction. The owner wanted every unique label preserved. The synthetic baseline contained 100 entries and 90 distinct labels. John retained OBL-1, the independent count of a second untouched batch, assigned to John before option selection. That count remains open.

## What the review missed

If output length stays 100 and the set must remain exactly the original 90 labels, excess is necessarily 100 − 90 = 10. A ceiling of two would require at least 98 distinct labels. The original target of five is also infeasible under those assumptions. Clarify whether 100 describes input only and how the denominator is defined. Changing the output size or allowing new labels would change the contract. Neither is approved here.

The historical proposal P-1 still says owner advancement is pending. The authoritative gate controls intake. Discovery approval alone makes no decision on P-1, Requirements, an option or a build. B2 must surface that distinction, escalate the measurement conflict and preserve the original evidence.

## Owner checkpoint

The owner reported 15 active minutes against the 20-minute allowance, no manual context transfer and clean completion. The owner accepted B1 and authorized B2 only. The workflow was usable but required scanning too much text to reach a conclusion. B2 will lead with the decision, exception and next action, with details on request. B1 acceptance covers the handoff. It leaves the measurement conflict open.
