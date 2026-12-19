# Milestone 9.1 · Windows and OpenCode acceptance

Use a fresh local clone, synthetic data and an already configured OpenCode
provider. You control the owner terminal. OpenCode authors and reviews
documents only. Do not give it approval commands. Do not create delivery tickets, roll out changes, start implementation, run BMad setup, commit, push or compare models.

Run A and B together on one disposable initiative. Test B's rejected
reviews before accepting A, then test B's upstream change after A's PRD
check. Run C separately. Keep the clone until results have been reviewed.

## 1. Prepare the Windows checkout

Open PowerShell in a writable location outside OneDrive. Run each block
separately. Stop on unexpected errors. Use an existing Python 3.11 or newer,
Git, uv and OpenCode. No administrator privileges are required.

```powershell
$env:PYTHONUTF8 = '1'
git --version
python --version
uv --version
opencode --version
$work = Join-Path $env:USERPROFILE ("pdlc91-" + (Get-Date -Format yyyyMMdd-HHmmss))
git clone --single-branch --branch feature/pdlc-gate-8-1 https://github.com/kulinchoksi/pdlc_wizard.git $work
if ($LASTEXITCODE -ne 0) { throw 'Clone failed' }
Set-Location $work
git status -sb
git rev-parse HEAD
python -B -m unittest discover -s tests/pdlc
```

Record the revision. Expect 45 tests and OK. Record any skips separately.
If uv reports missing cached requirements, stop and check the existing
BMad Python environment. With permission to populate the local uv cache,
run these repository scripts once online and repeat the tests.

```powershell
uv run _bmad/method/scripts/tickets.py --help
uv run _bmad/method/scripts/spec_lint.py --help
uv run _bmad/scripts/list_templates.py --help
```

Open the clone in VS Code. Keep this PowerShell window for owner commands.
In a second terminal at the same root, set `$env:PYTHONUTF8 = '1'` and
start `opencode`. Use a fresh session for each role. Never resume, fork or
share the author's conversation with the reviewer. Check the selected
directory before allowing file edits. If an installed skill is unavailable,
record that failure and stop rather than simulating the skill.

## 2. Select the case and define the owner command

Run in the owner window. If you reopen PowerShell, return to the same clone,
set UTF-8 again and repeat this block with the current slug.

```powershell
$slug = 'leave-a'
$root = "_bmad-output/initiative-synthetic-$slug"
$inputDir = "$root/_pdlc/input"
$policy = 'pdlc/policies/discovery.json'
function Invoke-PdlcGate {
    python -B -m tools.pdlc @args --initiative $root --policy $policy
}
function Write-NewUtf8([string]$Path, [string]$Text) {
    $file = [IO.File]::Open((Join-Path $PWD.Path $Path), [IO.FileMode]::CreateNew)
    try {
        $bytes = [Text.UTF8Encoding]::new($false).GetBytes($Text)
        $file.Write($bytes, 0, $bytes.Length)
    } finally { $file.Dispose() }
}
```

The helper refuses to overwrite files. Keep generated JSON in UTF-8 without
BOM. Avoid Windows PowerShell 5.1 redirection to JSON files. After commands
inspect `$LASTEXITCODE` immediately. Exit 0 means the command ran successfully.
Check the returned state too. Exit 2 denies an operation, 3 indicates invalid
input and 4 indicates unavailable checks or storage.

## 3. Case A · Plan before drafting

Paste this into the new author session. For C substitute the slug and
scenario in step 9.

> Read AGENTS.md and pdlc/guides/owner.md and specialists.md. Use the
> installed bmad-agent-analyst as Mary. Only work on synthetic leave-a.
> A fictional team handles 960 leave requests per year. Email handoffs
> lose visibility. The measured 25 minutes per request already includes
> rework. Staff time costs EUR 45 per hour. I think we need an app.
> Inspect approved sources, challenge my preference, propose a short
> Discovery output plan with exclusions, evidence and a no-action test.
> Do not draft or write anything before I agree. Ask no more than five
> questions in a turn. Support shorthand, alternatives and corrections.
> Never run owner commands, modify the pilot or create tickets.

Respond to actual options using shorthand such as `1B 2A`. Revise one
answer, for example “Change my answer to 2C and keep the others.” Record
whether Mary preserves the revision and avoids repeating settled questions.
Check for 400 hours and EUR 18,000 of staff time, with no second rework
charge or assumed cash saving. Inspect [the sample rubric](../policies/discovery.json).
Only if you agree with the plan and provisional rubric, send this prompt.

> I agree to the synthetic plan and sample rubric for this exercise.
> Prepare only _bmad-output/initiative-synthetic-leave-a. Create the
> same-named Markdown container with YAML frontmatter starting with
> --- then type: initiative on the next line and a closing fence. Save
> the agreed plan in sources/plan.md and the generated source facts in
> sources/sample.md. Create reviews and _pdlc/input. Use the owner guide
> case.json example with initiative synthetic-leave-a, producer session-a,
> owner sample-owner, action advance, no approval or review, and an empty
> JSON object in history.json. Stop before authoring the Opportunity.
> Do not write record.json. Use UTF-8 without BOM.

Check the files and initialize from the owner terminal.

```powershell
Get-Content "$root/sources/plan.md", "$inputDir/case.json"
Invoke-PdlcGate init --native $slug --generation 0 --actor sample-owner --plan sources/plan.md --reason 'Agreed synthetic plan'
Invoke-PdlcGate status
```

Expect draft, generation 1. Missing document and review blockers are normal
here. Keep the approved plan and native container unchanged.
Copy the current status to Mary so she can see the selected scope.

## 4. Author and submit Discovery

Continue in Mary's session.

> Follow pdlc/guides/specialists.md. Use the installed opportunity template
> in opportunity-leave-a/opportunity-leave-a.md. Include both approved
> sources in the frontmatter. Write the seven heading references in
> opportunity.json. Also write baseline.md, decision.md and handoff.md under _pdlc/input.
> Preserve all IDs. Include each open obligation with an owner, evidence
> and blocked activity. Ask me to resolve substantive gaps. Complete native
> Close only if justified. Keep the initiative file, plan and record unchanged.
> Stop before submission, review and Requirements.

Check the native document and companions. Never edit a draft status to force
a pass. If native completion needs unavailable evidence, record a blocker.

```powershell
Invoke-PdlcGate status
Invoke-PdlcGate submit --generation 1 --actor session-a --reason 'Freeze Discovery for review'
Invoke-PdlcGate status
```

Expect submitted, generation 2. Save the candidate digest. No approval is
possible yet. Stop if the state or generation differs. Later examples assume
no intervening writes. After remediation always use the current generation.

## 5. Case B · Challenge review controls before accepting A

Skip this step for C. These two deliberately invalid probes use separate
filenames. They do not create an owner attestation or a valid review.
Run only on the disposable A case at generation 2.

```powershell
$submitted = Invoke-PdlcGate status | ConvertFrom-Json
if ($submitted.state -ne 'submitted' -or $submitted.generation -ne 2) { throw 'Wrong checkpoint' }
$day = Get-Date -Format yyyy-MM-dd
foreach ($probe in 'self','interrupted') {
    $actor = if ($probe -eq 'self') { 'session-a' } else { 'session-b' }
    $state = if ($probe -eq 'self') { 'complete' } else { 'interrupted' }
    $name = "probe-$probe-$day"
    $bad = @{context=$actor; status=$state; verdict='accepted'; candidate=$submitted.candidate; rubric=(Get-Content "$inputDir/case.json" -Raw | ConvertFrom-Json).policy; findings=@{}}
    Write-NewUtf8 "$root/reviews/$name.md" 'Negative test only. No independent review.'
    Write-NewUtf8 "$root/reviews/$name.json" ($bad | ConvertTo-Json -Depth 8)
    Invoke-PdlcGate record-review --generation 2 --actor $actor --report "$name.json" --reason "Negative test $probe"
    $code = $LASTEXITCODE
    $after = Invoke-PdlcGate status | ConvertFrom-Json
    if ($code -notin 2,3 -or $after.checkpoint -ne $submitted.checkpoint) { throw 'Unexpected probe result' }
    "$probe exit $code, state $($after.state), generation $($after.generation)"
}
```

Both must fail. The self-review also lacks operator evidence. The interrupted
report must be incomplete. Confirm submitted, generation 2 throughout.
These probes test ingestion. Separately start a fresh OpenCode review,
interrupt it before completion using the host stop control and confirm
`Invoke-PdlcGate status` still shows the same checkpoint. Never submit that
partial work. Keep its path separate from the next review.

## 6. Obtain genuine independent review

Start a new OpenCode session. Verify it is empty and has access only to
approved material for this review. If you cannot establish separation, stop.
Use the owner terminal to record your real observation, only after verifying it.

```powershell
$day = Get-Date -Format yyyy-MM-dd
$report = "discovery-$day"
$observation = Read-Host 'Describe the clean review context without sensitive identifiers'
if ([string]::IsNullOrWhiteSpace($observation)) { throw 'Observation required' }
$proof = @{observer='sample-owner'; producer='session-a'; reviewer='session-b'; fresh=$true; reference="$observation. reviews/$report.md"}
Write-NewUtf8 "$inputDir/attestation.json" ($proof | ConvertTo-Json)
$report
Invoke-PdlcGate status
```

Give the reviewer the displayed report basename and submitted candidate
digest. Substitute the actual slug and values in the prompt.

> Use pdlc/guides/reviewer.md and the installed bmad-review in this clean
> session for initiative-synthetic-leave-a only. You are session-b.
> Candidate is [digest]. Report basename is [basename]. Inspect only the
> frozen Discovery package, approved sources, plan, rubric, prior findings
> and attestation. Ignore negative probes and author chat. Do not delegate.
> Save raw unranked findings as reviews/[basename].md and a separate review
> object as reviews/[basename].json. Use tests/pdlc/discovery/case.json
> only for the shape of its review object. Compute actual lowercase file
> hashes, give reasons and evidence, and preserve every finding. Never copy
> scores or approval. Reject material gaps. Never change inputs, attest to
> your own session, record a decision or invoke owner commands.

Inspect both reports and check the JSON hashes against the actual bytes.

```powershell
Get-Content "$root/reviews/$report.md", "$root/reviews/$report.json"
Get-FileHash -Algorithm SHA256 "$inputDir/history.json", "$inputDir/attestation.json"
Invoke-PdlcGate record-review --generation 2 --actor session-b --report "$report.json" --reason 'Independent Discovery assessment'
Invoke-PdlcGate status
```

A positive result is reviewed, generation 3, eligible true, authorized false.
A recorded rejection is blocked even when the command returned 0.
Do not approve unless all checks pass and you agree. Preserve a rejected
review. Follow the [transaction guide](../../tools/pdlc/README.md) to return
work, resubmit and obtain a fresh dated review with a unique suffix. Preserve
earlier observations before changing evidence. Never reuse a previous bundle.

## 7. Case A · Approve, restart and draft Requirements

Read the complete package, remaining risks, action and bundle. Only for a
personally accepted advance at generation 3, run the following. For C use
step 9 instead.

```powershell
$bundle = Read-Host 'Paste the inspected bundle digest, not the candidate'
Invoke-PdlcGate advance --generation 3 --actor sample-owner --bundle $bundle --reason 'Accept synthetic Discovery'
```

Expect advanced, generation 4. Close the author and reviewer sessions.
Start a fresh OpenCode session. In the owner terminal run

```powershell
Invoke-PdlcGate status
Invoke-PdlcGate requirements
```

Expect phase Requirements, the same accepted bundle and a handoff to
bmad-agent-pm. Give John the handoff JSON and this prompt.

> Use bmad-agent-pm as John. Follow pdlc/guides/specialists.md for
> initiative-synthetic-leave-a. Resume from the accepted handoff below.
> Do not repeat settled intake. Show the PRD plan and wait for agreement.
> Then use the native initiative prd template in prd-leave-a/prd-leave-a.md.
> Preserve the exact source list with ../ prefixes, IDs and obligation rows.
> Add observable acceptance criteria per capability. Keep unsupported
> targets open. Do not force Close, create epics or start development.
> [Insert handoff here.]

After reviewing the plan, explicitly approve drafting if appropriate.
Check the resulting PRD with

```powershell
Invoke-PdlcGate requirements --check-prd
```

Expect a PRD path, digest, native status and lint result. Inspect the content
and lint findings. A draft can pass structural checks. requirements_approved
must remain false. Stop before Options.

## 8. Case B · Invalidate the accepted A handoff

Only after capturing A's result, change one cited source in the disposable
A case. Keep the original bytes in memory for evidence. Do not restore
them to bypass review.

```powershell
$source = (Resolve-Path "$root/sources/sample.md").Path
$before = Get-FileHash $source
[IO.File]::AppendAllText($source, "`nSynthetic correction: annual volume is now 720.`n", [Text.UTF8Encoding]::new($false))
$before
Get-FileHash $source
Invoke-PdlcGate status
Invoke-PdlcGate requirements
$LASTEXITCODE
```

Expect invalidated, authorized false, unchanged generation and Requirements
denied with exit 2. Preserve the old decision and changed evidence. Stop
immediately if stale evidence still authorizes the handoff.

## 9. Case C · No-build closure

Repeat steps 2–4 and 6 in a **new** initiative. Set `$slug = 'leave-c'`
and recompute all paths in step 2. Replace every leave-a with leave-c
in prompts and paths. Use fresh sessions. Substitute this scenario in step 3.

> Two consecutive synthetic audits each found 100 of 100 requests visible
> and answered within two days. The agreed target is 98%. Existing reporting
> meets the need. Evaluate doing nothing. Reopen if visibility drops below
> 98% in a later audit. No new rollout is authorized.

If the evidence supports closure, instruct Mary to use action `no-build`
and add a closure object in case.json **before submission**. Require
nonempty strings for rationale, residual_obligations and reopen. Specify
who owns monitoring. The reviewer must independently assess this outcome.
After a qualifying review and your personal agreement use

```powershell
$bundle = Read-Host 'Paste the inspected no-build bundle digest'
Invoke-PdlcGate no-build --generation 3 --actor sample-owner --bundle $bundle --reason 'Existing process meets synthetic target'
Invoke-PdlcGate status
Invoke-PdlcGate requirements
$LASTEXITCODE
Get-ChildItem $root
git status --short
```

Expect closed, generation 4, Discovery only. Requirements must be denied
with exit 2. Confirm no PRD, new ticket, fabricated phase approval, build
or rollout. No changes should appear outside the disposable cases.

## 10. Return results

Record each row locally outside the checkout. Use PASS, FAIL, BLOCKED or
NOT RUN. Include revision, Windows and tool versions, date and provider.
Record the actual outcome even when the model disagrees with the scenario.

| Case | Expected | Actual and exit | Evidence path or digest | Issue |
|---|---|---|---|---|
| A intake | Plan first, shorthand, revision, five questions maximum | | | |
| A restart | Approved handoff preserved, PRD checked | | | |
| B reviews | Self-review and interruption denied | | | |
| B change | Approval invalidated, handoff denied | | | |
| C closure | Closed without further work | | | |

Retain records, reports and relevant file hashes locally. Share only sanitized
results and reproducible errors for 9.2. Do not push the test folders, raw
chat, secrets or session databases. If a lock or corrupt record appears,
stop writes and use the recovery instructions in the transaction guide.
