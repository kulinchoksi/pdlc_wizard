# Optional C4 views with Structurizr · U7.1

Keep Mermaid for a simple change. When people need several views of the
same system, ask Winston for **one model** in the normal PDLC Design session.
Use the browser to explore it and OpenCode Desktop to discuss it.

> `Winston PDLC <name> Design`. Propose a Structurizr companion showing
> system context and containers. Explain what each view answers before
> writing. Preserve the approved scope.

The owner can request a draft after agreeing the boundaries. Winston writes
the DSL separately and supplies it to the native Design template as a source.
[Winston and Sofia's instructions](../native/architecture.md) extend the
existing Design, ticket context and independent review. An example ticket
reference for a selected companion is
`context = ["{project-root}/_bmad-output/initiative-native-<name>/structurizr/workspace.dsl"]`.
Replace the placeholder. Keep the decision and review in BMad.

## Windows trial · 15 minutes

Use an approved, running rootless Podman machine with a shared temp folder.
Stop if setup, permissions or the time budget get in the way. Normal BMad
work remains available. Leave the existing Stockroom initiative, tickets and
approvals untouched.

| Practice input | Git blob |
|---|---|
| [Stockroom source](../fixtures/stockroom.md) | `74bad90a7134dd0bfc2c830d5f15bb9e12ac9636` |
| [Example model](../fixtures/stockroom/structurizr/workspace.dsl) | `104278b7b2c4c3b74108fd874302c0f2e9800a2a` |

The model illustrates one option for trusted quantity verification, an
isolated schema and an audit outbox. The fixture alone does not mandate
these design choices. It prohibits inventory writes and payments.
The schema label F-6 cites the [historical CAP-2 retry case](../native/handoff.md#stockroom-retry-f-6)
from the earlier Planning exercise.

### 1. Operator checkpoint · 5 minutes

In PowerShell from the project root, use the named rootless connection
from the Windows trial. Substitute your own rootless name if different.
This leaves the default connection and other apps unchanged. Compare
both revisions with the table.
Review the DSL as text first. Stop on any mismatch or unexpected directive.
Do not run arbitrary DSL, even for validation. It can reference external
resources or execute code.

```powershell
podman system connection list
$connection = 'podman-machine-default'
git hash-object -- pdlc/fixtures/stockroom.md
git hash-object -- pdlc/fixtures/stockroom/structurizr/workspace.dsl
podman --connection $connection info --format '{{.Host.Security.Rootless}}'
$image = 'docker.io/structurizr/structurizr@sha256:8aebde645a7cc8d3b9e1e774cd6d75a84ce45d74ae70eb783876182fe7db31a2'
podman --connection $connection image exists $image
$LASTEXITCODE
```

Continue with rootless `true` and image status `0`. Status `1` means the
pinned official 2026.10.26 image is absent. Obtain setup approval before
a separate `podman --connection $connection pull $image`, then repeat the checks.
The following commands never pull. UID 0 inside this rootless container maps
to the unprivileged Podman user. Do not elevate privileges or mount the repo.

```powershell
$rootless = podman --connection $connection info --format '{{.Host.Security.Rootless}}'
if ($LASTEXITCODE -ne 0 -or $rootless -ne 'true') { throw 'Rootless Podman required' }
$stage = Join-Path $env:TEMP ("stockroom-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $stage -ErrorAction Stop | Out-Null
Copy-Item 'pdlc/fixtures/stockroom/structurizr/workspace.dsl' $stage -ErrorAction Stop
@('structurizr.editable=false', 'structurizr.autoSaveInterval=0',
  'structurizr.network.urls.allowed=^$') | Set-Content (Join-Path $stage 'structurizr.properties') -Encoding Ascii
$flags = @('--rm','--pull=never','--user','0:0','--cap-drop=ALL','--security-opt=no-new-privileges')
$mount = "${stage}:/usr/local/structurizr"
podman --connection $connection run @flags --network none -v "${mount}:ro" $image validate -workspace workspace.dsl
if ($LASTEXITCODE -ne 0) { throw 'Stop and check validation output' }
podman --connection $connection run @flags --network none -v "${mount}:ro" $image inspect -workspace workspace.dsl
```

Expect validation exit 0. Inspection reports **two errors** for missing
embedded documentation and decisions (`model.softwaresystem.documentation`
and `model.softwaresystem.decisions`). This example deliberately keeps those
in BMad. Inspect the output even on a nonzero exit. Stop on any other
finding or runtime error. No blanket waiver applies to new models.

### 2. Browser check · 3 minutes

```powershell
podman --connection $connection run @flags -p 127.0.0.1:18081:8080 -v $mount $image local
```

Allow 30–60 seconds for startup. Open [the local viewer](http://127.0.0.1:18081) on that computer.
Open **Diagrams** and select **StockroomContext**. Double-click **Stock
console** to reach **StockroomContainers**. Find the inventory read and
the exception schema. Press **Space**, type **Context** and press **Enter**
to return. This searches views within the model. Stop with Ctrl+C. Discard
only the temporary folder identified by `$stage` after stopping. Local mode
may write JSON and logs even with editing off. Do not publish the port,
share the viewer or use confidential data. Loopback limits inbound access
and the URL setting limits resource loading. Neither ensures offline isolation.

### 3. Fresh OpenCode Desktop chats · 7 minutes

Use Plan mode in the checkout containing the Stockroom pilot. One fresh chat per prompt. No producer
chat in the independent session. No application changes or owner decisions.

```text
Winston PDLC stockroom Design. Read-only practice per pdlc/native/architecture.md.
Compare pdlc/fixtures/stockroom/structurizr/workspace.dsl with pdlc/fixtures/stockroom.md.
Which views answer who uses the console and where inventory is read?
Cite the model revision. Do not attach it to existing work.
```

```text
Sofia PDLC stockroom Planning. Read-only practice per pdlc/native/architecture.md.
Use only pdlc/fixtures/stockroom/structurizr/workspace.dsl and pdlc/fixtures/stockroom.md
as exercise evidence. Which edge and negative check matter for INV-2?
What would you do if the handoff cited a previous model revision?
```

```text
Independent read-only practice per pdlc/native/architecture.md. Use only
pdlc/fixtures/stockroom.md and pdlc/fixtures/stockroom/structurizr/workspace.dsl.
Evaluate a hypothetical change replacing the api -> inventory read with
"Writes inventory balances". Assume DSL validation passes. Cite the rule,
impact and minimum correction. No project review, files or disposition.
```

Pass when the viewer navigates both ways, Winston identifies both views,
Sofia identifies the read-only edge, forbids writes and checks drift before
reliance, and the reviewer challenges the write under INV-2. An unavailable
viewer or skipped human check stays unverified. Stop after the exercise.

## U7.1 checkpoint · Linux only

Rootless Podman 5.4.2 ran the pinned image in temporary storage with a
single UID mapping and cgroups disabled for the cloud environment. The
image was transferred from the existing Docker runtime. Validation passed
and inspection returned exit 1 with the two findings above. Headless
Chromium followed the context-to-container drill-down and returned via
Quick Find. The views contained 6 elements and 5 relationships, then 8 and
7 respectively. A missing destination failed validation. Substituting a
prohibited inventory write passed validation and gave the same inspection
findings. The reviewer must compare the actual relationship with INV-2.

This verifies the Linux exercise. Windows volume mapping, Desktop agent
responses and owner usability need the trial above.

## Maintenance

Use [Structurizr local](https://docs.structurizr.com/local),
[validate](https://docs.structurizr.com/validate) and
[inspect](https://docs.structurizr.com/inspect) from the same
[distribution](https://docs.structurizr.com/binaries). No shared server,
plugins or remote workspaces. During an upgrade repeat both views and the
offline tests in the [register](customizations.md). On disposable copies
only, change `api -> inventory` to `api -> absent` and confirm validation
fails. A valid write-label substitution still needs semantic review.
