# Tool Development Admin Setup

**Status:** closed<br>
**Definitions:** inline below<br>
**Contract owner:** Admin<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Target project root:** {path}<br>
**Flight profile:** `tool-dev`<br>

## Definitions

- **Source:** Bootstrap's `.syspilot/bootstrap.md` contains the Setup Decision
  Records. This Contract is the committed `.syspilot/setup-admin-contract.md`
  copied from the selected profile's `entry`.
  Core license assets come from the pinned Core commit. The profile's
  `profile.toml` defines its Card, entry and installable Contracts. Detailed
  installation and preservation requirements are in
  `docs/syspilot/requirements/req_setup.rst` in the pinned Core source.
- **Status:** `open` is pending, `done @ <sha>` cites the Owner's evidence
  commit, `checked @ <sha>` records the named checker's acceptance, `reopened`
  records a finding, and `n/a` requires a reason. The Contract is `active`,
  `blocked` with a concrete blocker, or `closed` after Project Manager's ACK.
  Preserve the Setup branch and existing project files for recovery.
- **Plan:** Inspect the target, configured Actor folder, session tools, local
  and remote branches, occupied and ignored destinations, and the clean-tree
  state. Missing required file, terminal, Actor or messaging tools are explicit
  blockers with enablement guidance. Run pre-write `git check-ignore` for
  `.github/instructions/`, `.syspilot/LICENSE` and conditional
  `.syspilot/NOTICE`. An audited,
  platform-appropriate script uses the same operations for `--dry-run` and
  execution; the dry run reports all creates, retains, collisions, approved
  integrations, verification and blockers before confirmation.
- **Plan defaults:** Propose the project folder name, existing release trunk
  and `development` integration branch, or `main` and `development` for a new
  repository. Single-branch mode is an explicit User choice. Inspect each
  remote: use a local integration branch, track an agreeing remote-only
  branch, or create it from the release branch only when absent. Conflicting
  remotes or unresolved collisions block. Default to every Contract in
  `profile.toml`; `contract-documents.md` and `change.md` are mandatory.
  Preserve existing coding guidelines or propose
  `scaffold/coding-guidelines.md`. Record project name, branches, Contracts,
  guidelines, toolchain, collisions, additive integrations and authorization
  for execution, commit, merge, Crew1 sync and handoff in one plan. Commit
  the plan for the User's single confirmation (`checked @ <plan-sha>`).
  Material changes require approval of the revised committed plan.
- **Tools and documentation:** The plan identifies Python 3.13+, `uv` and
  Sphinx-Needs 4.1.0+, their paths and versions, and any installation method
  and destination. Reuse suitable environments; authorize additions before
  installation and verify them in a fresh process. Preserve an existing
  ontology and documentation environment independently; otherwise install the
  profile ontology and neutral documentation scaffold. Use a literal
  `needs_from_toml` binding only with a supported version, and approve existing
  documentation integrations additively. Provision or reuse the Crew1
  environment from a reproducible source without changing a preserved main
  environment; record its executable and version before verification.
- **Installation:** Install the approved profile role cards, Contracts and
  generated registries in project-named folders, coding guidelines, instructions
  in `.github/instructions/`, all profile skills in
  `<jarvis-actors-folder>/skills/`, and ignored `.syspilot/stats/`. No profile
  skills go in `.github/skills/`. Substitute confirmed branch placeholders only
  in `change.md` and `release.md`; keep `model-considerations.md` unchanged.
  Retain identical files; differing release-owned license assets block and other
  differing destinations require approved integration. Ignored required outputs
  block without an approved policy change. Preserve both Setup records outside
  the installed Contracts.
- **Baseline:** `.syspilot/project.toml` records `schema_version = 1`,
  `source_repo`, `source_tag`,
  `source_commit`, `flight_profile = "tool-dev"`, `project_name`,
  `release_branch`, `integration_branch`, `installed_contracts` and
  `baseline_status`. Copy the pinned `LICENSE` and conditional `NOTICE` to
  `.syspilot/`, preserving root license files. The baseline stays `preparing`
  until Continuation, the User-checked Setup Plan, Project Installation and
  Actors, Crew & Resources are complete and verification evidence is satisfied.
  Verification & Baseline sets it to `verified`; a later integration failure
  blocks handoff without reverting it.
- **Actors and resources:** Create or retain root Admin, Project Manager and
  Research, plus Architect, Admin, Developer, Technical Writer, Tester and
  Quality in the `Crew1` worktree. Created Actor summaries are the profile
  seeds rendered as single lines (`../skills` for root, `../../skills` for
  crew). Replace a newly created Admin's temporary context with its seed; a
  pre-existing Admin self-checks its role-card reference. Inspect other
  pre-existing memory read-only and request consent before onboarding an Actor
  with missing references. Verify each Actor's enclosing worktree and
  ignore state; add `.github/agents/` to the target `.gitignore` unless
  tracked. Declare compatible `Crew1`, release and integration branch, and
  `release-slot` resources without acquiring them. Verify registered Actor
  addresses and the Crew1 worktree separately. Stage 2 creates Actors through
  `jarvis_createActor` without an `initialMessage` or explicitly opening chats.
  Disclose and leave `jarvis.actors.openSessionOnCreate` unchanged; a chat
  opened by Jarvis under the effective setting does not block Setup. Do not edit
  other Actors' memory or model settings. Root Actor manual creation may be
  offered when the tool is missing, with name-by-name User confirmation;
  missing Crew1 creation requires `#jarvis_core_createActor` in the open
  workspace and blocks continuation.
- **Verification and integration:** Verify source integrity, declared output
  inventory, installed structure, Actor registration and project preservation.
  The allowed changes are the two Setup records, recorded Bootstrap Jarvis
  side effects, declared outputs and approved integrations. Record the strict
  documentation warning count; it must be zero. After Verification & Baseline
  is done and the record agrees with the baseline, commit and merge into the
  confirmed integration branch, leaving a distinct release branch untouched.
  Verify committed license assets, sync Crew1 to the integrated detached commit
  and run the target strict build there with zero warnings.
- **Handoff:** Record the integrated state, Crew1 sync evidence and handoff
  summary in a pre-transfer commit. Mark Handoff Readiness `done @ <sha>`
  using that evidence commit, set `Current responsibility` to Project Manager
  and append the Handover log in one commit on the integration branch. Send
  `Installation complete, welcome to this project`
  with profile, branches, installed Contracts, selected ontology and path,
  and a request for Project Manager to review ontology fit. On send failure,
  preserve the transfer commit and provide the User the manual chat, record
  path and refresh route. Report sent/awaiting until Project Manager refreshes
  context, verifies the transfer and readiness, records `checked @ <sha>` in
  its ACK commit and closes the Contract.

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-18T16:54:58Z | Admin | Project Manager | Verified installation and Crew1 sync ready for review |

## Intent

Install the selected Tool Development profile and transfer the verified project
and Crew1 to Project Manager.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Continuation** | Admin | Admin's context and role are refreshed; the Bootstrap handover, Setup Decision Records and this record agree; acknowledgement is committed before other target writes. | — | done @ 7cb86b4858692fe793472cfe07e9d093635f4735 |
| **Setup Plan** | Admin | Preflight, execution-path dry run, dispositions and authorization scope are recorded in a reviewable consolidated plan. | User | checked @ b7a5f1cbce2b01ef03ba578da10583f02f6835bd |
| **Project Installation** | Admin | The approved profile inventory is installed and matches the plan and pinned sources. | — | done @ 6cb7ad94b8a5a9cb1daba5c7951a71690d099913 |
| **Actors, Crew & Resources** | Admin | The declared Actors, Crew1 and resources are established; seeds, existing memory and ignore boundaries are verified. | — | done @ 6cb7ad94b8a5a9cb1daba5c7951a71690d099913 |
| **Verification & Baseline** | Admin | Integrity, inventory, preservation and the zero-warning documentation build pass; the verified baseline agrees with this record. | — | done @ 430b9ac7ad93570f28db0face3145b1604074cd7 |
| **Integration & Crew1 Sync** | Admin | The approved outputs are integrated, committed license assets verified, and Crew1 synced with a zero-warning build. | — | done @ a30d412bf830a5795d477d25da16b1706a186fae |
| **Handoff Readiness** | Admin | Verified Setup is integrated, Crew1 is synchronized, and the handoff summary is recorded. | Project Manager | checked @ 394b92bffdb72c524bf5ea79b186d2c570f8835a |

## Records

### Continuation acknowledgement

Admin refreshed its context and read the pinned Tool Development Admin role
card. The Bootstrap record has one Initiator-to-Admin handover; its decision
records identify `tool-dev`, `v0.13.0` and commit
`28fe097b15cfb40fc6d00ea75d33d77427ec427f`. The installed contract matches
the selected profile entry (Git blob `ee1db6ea39e6a131bffee32847e8349837f80d99`).
The requested handover commit is an ancestor of the current Setup branch;
the User confirmed the current Bootstrap record governs. Jarvis model listing
and Actor creation tools are now available.

### Setup Plan

Project name confirmed by the User: `syspilot_try`.

Revised consolidated plan approved at `b7a5f1cbce2b01ef03ba578da10583f02f6835bd` (previous versions approved at `f607f692add1de758fdd7dfe9aa49a06987b1781` and `12666971e3f8130566657811fce7dc5eae01db57`):

- Source: `v0.13.0` at `28fe097b15cfb40fc6d00ea75d33d77427ec427f`; the source checkout is clean and its tag resolves to that commit.
- Branches: no remote or trunk exists. Create release `main` at the initial commit `8381498b9fc9280007db023fa49648df368d4afd` (which already contains the two Setup records); create `development` from `main`, merge Setup into `development`, and leave `main` untouched thereafter. Keep `setup/syspilot-v0.13.0` for recovery.
- Install all five profile Contracts: `contract-documents.md`, `change.md`, `release.md`, `process-change.md`, and `model-considerations.md`; eight role cards, generated registries, profile instructions and six profile skills. Bind branch placeholders only in Change and Release.
- Create the profile ontology at `docs/syspilot_try Ontology/`, neutral Sphinx documentation, and the profile guidelines at `docs/coding-guidelines.md`. No existing documentation or ontology was found. Install the pinned Core `LICENSE` under `.syspilot/`; the source has no `NOTICE`.
- Preserve Jarvis's existing ignored instruction and skill files, Admin metadata and generated agent file. Add `.jarvis/actors/`, `.github/agents/`, `.syspilot/stats/`, `.venv/` and `docs/_build/` to the existing `.gitignore`; create ignored `.syspilot/stats/`. No other occupied output collision was found and required outputs are not currently ignored. Existing untracked files are Jarvis bootstrap side effects and `.gitignore`; none will be discarded.
- Tools: `/usr/bin/python3` is Python 3.9.6; `uv`, Sphinx and Sphinx-Needs were not found. Python 3.13+, `uv` and Sphinx-Needs 4.1.0+ are required. Homebrew proposed building 18 dependencies from source, including LLVM and Rust; Admin stopped it during downloads, before any formula was reported installed. Replace that approach with `/usr/bin/python3 -m venv /Users/norman/.local/share/syspilot/tools/uv`, then install the downloaded PyPI `uv` 0.14.0 arm64 wheel into that isolated environment. Its SHA-256 `facb765f1064d5831935155ff350e181a691aeb57671edac3df03e4fc19c43ee` matches PyPI. Use its absolute `bin/uv` to download Python 3.13 into its user-managed Python directory and provision the root `.venv` and `syspilot.worktrees/Crew1/.venv` from the pinned profile's `docs/requirements.txt`, including Sphinx-Needs. Verify exact paths and versions in fresh processes. This downloads packages and changes the named user tool directory and uv cache, not the Homebrew prefix.
- Create root Project Manager and Research, and Architect, Admin, Developer, Technical Writer, Tester and Quality in `Crew1`, via Jarvis with rendered profile seeds and without initial messages. Retain the existing root Admin and its model; replace its temporary context with the profile seed after the role card exists. Declare `Crew1`, `main`, `development`, and `release-slot` resources. Actor registration does not establish a live session working directory. Jarvis may open chats according to `jarvis.actors.openSessionOnCreate`; that setting is not changed and its effective value is not observable here.
- Verify source and output integrity, Actor registration and worktree boundaries, project preservation and a zero-warning strict Sphinx build with `.venv/bin/sphinx-build -b html -W --keep-going docs docs/_build/html`; commit, merge, verify the committed license, synchronize detached Crew1 to the integrated commit and run the same strict build there. Record readiness, transfer responsibility and send the specified Project Manager handoff; await its ACK.
- Installation script: session file `files/install_tool_dev.py`, SHA-256 `8f55ed187a2fadfa49ff876bb20ee2be29a34a8375207e385e1489d0ee5112f1`. The revised `--dry-run` retains the installed files and proposes only the `docs/requirements.txt` compatibility integration; no other collision or ignored required output was found. Dry run and execution use the same file-operation path. Actor creation, resources, branches, environment provisioning and verification are separate declared tool operations.
- Authorization requested: execute the above plan, including downloads, the additive ignore edit, repository commits and merge, Actor and resource creation, Crew1 synchronization and handoff. Any material change requires a revised committed plan and renewed approval.
- Progress under the previous approval: profile files and the additive ignore edit were installed but not yet committed; the two branches, eight new Actors, detached Crew1 and four resources were created. Their preservation and verification remain subject to the gates below.
- Compatibility revision requiring approval: the profile requirements' unrestricted Sphinx-Needs selected 9.4.0, which emits three ontology deprecation warnings and fails the required strict build. Installing 4.2.0 with Sphinx 8.2.3 yields a zero-warning root build. Change the installed `docs/requirements.txt` line from `sphinx-needs>=4.1.0` to `sphinx-needs>=4.1.0,<5` so future environments reproduce the compatible major version; all other profile requirements remain unchanged. Both existing environments already use Sphinx-Needs 4.2.0.

### Project Installation

Installed all eight role cards, the five selected Contracts, their registries,
the profile ontology and instructions, six profile skills, guidelines, neutral
documentation and Core license. The installer verified its declared byte
inventory; the only approved source deviation is the Sphinx-Needs version cap.
The existing Jarvis-managed files were retained and `.gitignore` was extended.

### Actors, Crew & Resources

Jarvis created root `Project Manager` and `Research`, and `Architect@Crew1`,
`Admin@Crew1`, `Developer@Crew1`, `Technical Writer@Crew1`, `Tester@Crew1`
and `Quality@Crew1`; root `Admin` was retained and its temporary context
replaced with the rendered seed. Each new Actor's metadata and context match
its rendered seed; all nine metadata directories are in the main Git worktree
and ignored. Jarvis lists all nine addresses. `Crew1` is independently
registered as a detached worktree at `/Users/norman/dev/syspilot.worktrees/Crew1`.
Resources `Crew1`, `main`, `development`, and `release-slot` were declared.
These observations do not establish live Actor session working directories.

The root and Crew1 environments respectively use
`/Users/norman/dev/syspilot/.venv/bin/python` and
`/Users/norman/dev/syspilot.worktrees/Crew1/.venv/bin/python`, both Python
3.13.18, Sphinx 8.2.3 and Sphinx-Needs 4.2.0. The installed uv executable is
`/Users/norman/.local/share/syspilot/tools/uv/bin/uv`, version 0.14.0.
Both environments were provisioned from `docs/requirements.txt`, with the
approved Sphinx-Needs compatibility cap.

### Verification & Baseline

The clean pinned source and the installed inventory matched the audited
installer, including the approved requirements constraint; the tracked changes
are the Setup records and declared outputs. The baseline values match the plan.
`.venv/bin/sphinx-build -b html -W --keep-going docs docs/_build/html` succeeded
with **0 warnings** using Sphinx-Needs 4.2.0. The first attempt with 9.4.0
reported three deprecation warnings; the compatible version and fresh generated
styles resolved them without suppressing warnings.

### Integration & Crew1 Sync

`development` was fast-forwarded to verified Setup commit
`580fbd28706fa47fb82098b71e986606fe2b937c`; `main` remains at
`8381498b9fc9280007db023fa49648df368d4afd`. The committed `.syspilot/LICENSE`
SHA-256 is `49d3266662eb78d1f8a4823005dc8d8d83777d54dc1877c4984468e8a7e8607d`,
matching the pinned Core license. Crew1 was synchronized detached to
`580fbd28706fa47fb82098b71e986606fe2b937c`; its
`.venv/bin/sphinx-build -b html -W --keep-going docs docs/_build/html`
succeeded with **0 warnings**, and its tracked worktree is clean.

### Handoff Readiness

The `tool-dev` installation is verified on `development`, with release branch
`main` unchanged and Crew1 synchronized. Five Contracts are installed:
`contract-documents`, `change`, `release`, `process-change`, and
`model-considerations`. The selected profile ontology is
`docs/syspilot_try Ontology/ontology.toml`. Project Manager should explain
the ontology's artifact types and review their fit with the User.

### Project Manager ACK

Context, role card and this Contract were re-read. Verified at `394b92b`: `development` is checked out and carries the transfer commit assigning Project Manager; `main` is unchanged at `8381498`; Crew1 is detached at `580fbd2`; the strict build (`-W`) on the root worktree exits 0; the tracked tree is clean. Handoff Readiness is accepted and the Contract is closed. Ontology fit review with the User is portfolio follow-up, not a Setup obligation.
