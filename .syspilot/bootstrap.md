# Pristine Syspilot Setup: Bootstrap

## Intent

Install Syspilot from the start prompt's source repository into this workspace
and hand off profile installation to a root Admin Actor.

Materialize this file as `.syspilot/bootstrap.md` at the target project root.
The initiating Copilot session owns every Goal and records pre-handoff progress
here. `Admin Handoff` remains open in the committed record; report its outcome
in the initiating session without changing that record afterward.

Use the source repository from the start prompt and resolve the supplied tag,
or the latest published SemVer tag if none was supplied, to its full commit SHA.

Shipped Flight Profiles are under `profiles/<id>/` in the pinned Core source.
Profiles conform to the package interface in
`docs/syspilot/requirements/req_flight_profiles.rst` in that source.

## Goals

| Goal | Oracle | Status |
|---|---|---|
| **Git Workspace** | Git is available; new repositories start on `main`. The User approves initialization of existing non-Git project files and, before committing changes, continuation with an existing `.syspilot/project.toml`. Uncommitted project changes, respecting `.gitignore`, are committed separately before Setup records. | done |
| **Setup Branch** | The current branch is `setup/syspilot-v0.13.0`. | done |
| **Jarvis Core and Jarvis Flow Installation** | `enthali.jarvis-core >= 0.42.0` and `enthali.jarvis-flow` are available in this VS Code profile; this session can list models and create Actors. | open |
| **User Selects Flight Profile** | The User selected `tool-dev` (Tool Development). | done |
| **Admin Setup Contract** | The selected profile's `entry` is committed as `.syspilot/setup-admin-contract.md` on the Setup branch. | done |
| **Admin Handoff** | The handover and Setup Decision Records are committed. A new Admin is created through Jarvis with a listed Terra or Sonnet model and the initial prompt; for an approved existing Admin, the User receives that prompt. The creation path and model, manual handoff, or blocker are reported. | open |

## Handover log

| Date-Time | From | To | Note |
|---|---|---|---|
| pending | Initiator | Admin | Stage 2 continuation |

### Initial prompt

Use the User's language, or English if ambiguous, preserving paths and names.

> In `<project-root>`, verify the handover in `.syspilot/bootstrap.md` at
> `7ee12342dda4a9455b063a22f007425ffffa9114`, then execute `.syspilot/setup-admin-contract.md`.

## Setup Decision Records

| Record | Value |
|---|---|
| Source repo | https://github.com/enthali/syspilot |
| Core tag & full SHA | v0.13.0 @ 28fe097b15cfb40fc6d00ea75d33d77427ec427f |
| Setup branch | setup/syspilot-v0.13.0 |
| Flight Profile | tool-dev (Tool Development) |
| Profile source | pinned Core commit 28fe097b15cfb40fc6d00ea75d33d77427ec427f |
| Next Contract | `.syspilot/setup-admin-contract.md` (from the selected profile's `entry`) |
| Existing actors before | none (`.github/agents/` absent) |
