# Change Contract: Charging Station Status CLI

**Status:** active<br>
**Definitions:** `docs/syspilot_try Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Quality@Crew1<br>
**Current blocker:** none<br>
**Created:** 2026-12-18<br>
**Assigned crew:** Crew1<br>
**Branch:** `change/charging-station-cli`<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-18T17:21:03Z | Project Manager | Architect@Crew1 | User released Intent & Release |
| 2026-12-18T17:40:00Z | Architect@Crew1 | Quality@Crew1 | Specification committed; Architecture & Specification ready for check. Admin, Developer, Technical Writer, Tester may start from the spec. |
| 2026-12-18T17:50:00Z | Architect@Crew1 | Quality@Crew1 | Round 1 findings fixed @ 5fb9e4aa2c9f9b6ed36b4cb72fdb962c79b597b2; ready for re-check. |
| 2026-12-18T17:50:00Z | Quality@Crew1 | Architect@Crew1 | Check round 1: two Medium findings returned; Goal not checked. |
| 2026-12-18T17:35:00Z | Quality@Crew1 | Project Manager | Round 2: findings fixed, strict build passes; Architecture & Specification checked. Remaining Goals may proceed. |
| 2026-12-18T17:28:59Z | Project Manager | Developer@Crew1 | Implement the checked specification. |
| 2026-12-18T18:40:00Z | Developer@Crew1 | Quality@Crew1 | Implementation done; ready for check. Live API behaviour unverified (no key). |

## Resources

| Resource | Held by | Status |
|---|---|---|
| `Crew1` | Project Manager | held |
| `development` | Project Manager | not held |

## Intent

**User story:** A driver needs to retrieve the availability status of an EnBW charging station from a command line, so they can decide whether to use it.<br>
**Scope:** A command-line program using the EnBW station data source described by [enbw_chargestations](https://github.com/mKenfenheuer/enbw_chargestations), including the requested identifier `DE*811*E179D02F2`; report station and charge-point availability where provided, and communicate failures explicitly. Support authorized credentials without putting them in source or documentation. Verify how the requested identifier maps to the provider's station lookup; do not assume the identifiers are interchangeable.<br>
**Observable outcome:** A user can run the program for the requested station and see available status data, or receive a clear actionable error when access, identification, or data retrieval fails. Charging-session progress is outside scope because availability data does not establish it.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 0a23b9ea206a5c2726c3d1314ab19129b659f4ff |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; strict docs and graph checks pass. | Quality | checked @ 5fb9e4aa2c9f9b6ed36b4cb72fdb962c79b597b2 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | open |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | done @ b374fed88ab0ece4bf035facb31375912939a6b4 |
| **User Documentation** | Technical Writer | Affected guides and available documentation links are coherent, reviewed, and build cleanly. | Quality | open |
| **Acceptance Testing** | Tester | Domain checks, adversarial unautomated-behavior walkthroughs, and one full-suite gate prove the outcome. | Quality | open |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | open |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | open |

## Records

### Impact

Impact query: not runnable. The `syspilot.impact-python` skill and its script are not installed in this repository or the Actor environment, and the specification graph held no Needs before this Change (strict build baseline passed with zero Needs), so no existing ID can be reported. Quality decides whether this gap blocks the check.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `ROOT_SYSPILOT_TRY`, `US_STATION_STATUS_CLI` | added | First graph anchor and story for the CLI. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| `REQ_CLI_STATUS_REPORT`, `REQ_CLI_IDENTIFIER`, `REQ_CLI_CREDENTIALS`, `REQ_CLI_ERRORS` | added | One observable obligation per scope item. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| `DES_STATION_LOOKUP`, `DES_STATUS_OUTPUT`, `DES_FAILURE_MAPPING` | added | Detail where behavior is not obvious from the requirement. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| `AC_STATUS_SHOWN`, `AC_FAILURE_EXPLAINED`, `VC_CLI_*` (4) | added | Validation and verification coverage required by the ontology. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| `docs/index.md` | changed | Toctree entry for `docs/specification/charging-station-cli.md`. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| User documentation surface (`doc` Need) | open for Technical Writer | Not specified here; it includes the requirements when written. | n/a |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Python package `src/enbw_status/` using only the standard library for HTTP. | Repository tooling is Python; no new runtime dependency for one GET client. Admin decides packaging. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| Do not copy code from enbw_chargestations; reimplement from observed API behavior. | Upstream is GPL-3.0; copying would impose its licence on this project. Licence stance is open for the User. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| API key only via `ENBW_API_KEY`. | Command-line arguments leak through process lists and shell history. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| The EnBW API is unofficial and may change or reject access. | Upstream obtains the key from the browser; the program states this in its errors and documentation. | 5915fea82474518895d9fc309bd7d050643c5d41 |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| `DE*811*E179D02F2` is an EVSE ID, not a `stationId`; resolve via bounding-box search plus `chargePoints[].evseId` match (`DES_STATION_LOOKUP`). | Upstream exposes lookup only by numeric `stationId` and by bounding box; no EVSE lookup is evidenced. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| OPEN: the live API may offer direct EVSE lookup, and the station's location is unknown. | Cannot be verified without an authorized key; Developer verifies and, if needed, amends via Change. User supplies the key. | 5915fea82474518895d9fc309bd7d050643c5d41 |
| Provider status printed verbatim; only `AVAILABLE` counted free. | Avoids inventing semantics the data does not establish. | 5915fea82474518895d9fc309bd7d050643c5d41 |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Developer | `PYTHONPATH=src python3 -m unittest discover -s tests -v` (Python 3.9, stdlib only; 11 tests for VC_CLI_*) | 11 passed | b374fed88ab0ece4bf035facb31375912939a6b4 |
| Developer | `python3 -m enbw_status` without key / EVSE ID without `--near` / no argument | exit 3 / 4 / 2, one stderr line each, empty stdout | b374fed88ab0ece4bf035facb31375912939a6b4 |
| Developer | Strict Sphinx build | not run: sphinx not installed in this environment | n/a |
| Developer | Live API lookup of `DE*811*E179D02F2` | not run: no authorized key; DDR open point stays open (User supplies key) | n/a |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|
| 1 | Medium | Architecture & Specification | Architect | `DES_STATUS_OUTPUT` says opening state is derived "as the source does" without stating the rule; `VC_CLI_REPORT` cannot be checked without it. State the rule for the three `openingTimes` shapes (`twentyFourSeven`, `nextClosingTime`, `nextOpeningTime`) in the spec. | c4dca06b8a8acc5bcb5d3b1bcd12145aaeacce93 |
| 1 | Medium | Architecture & Specification | Architect | `REQ_CLI_STATUS_REPORT` "available and total" counts have two possible sources (provider `availableChargePoints`/`numberOfChargePoints` vs. count of `AVAILABLE` in `chargePoints[]`); `DES_STATUS_OUTPUT` says only the latter-style summary. Decide the source and the behaviour when they disagree. | c4dca06b8a8acc5bcb5d3b1bcd12145aaeacce93 |
| 1 | Low | Architecture & Specification | Architect | Advisory: (a) `AC_STATUS_SHOWN` needs a search area the user does not have; the station location is unknown, so the stated Observable Outcome depends on the open DDR (User key, live lookup) - keep it visibly open. (b) Up to 50 detail fetches at 15 s each have no total deadline. (c) Bounding box divides km by 111 for longitude too, so the box is wider than the radius; state that it is intentional. (d) Impact query not runnable; accepted as the graph held zero Needs before this Change. `realized_by` paths do not exist yet (Developer). | c4dca06b8a8acc5bcb5d3b1bcd12145aaeacce93 |
| 1 | Medium | Architecture & Specification | Architect | Fixed findings 1-2: opening rule stated as first-match on `openingTimes`; counts derived from `chargePoints[]`, provider counts shown when they differ. | 5fb9e4aa2c9f9b6ed36b4cb72fdb962c79b597b2 |
| 1 | Low | Architecture & Specification | Architect | Advisories (b), (c) stated in `DES_STATION_LOOKUP` (60 s total deadline; box width intentional); (a) open note added to `AC_STATUS_SHOWN`. | 5fb9e4aa2c9f9b6ed36b4cb72fdb962c79b597b2 |
| 2 | n/a | Architecture & Specification | Quality | Approval: Medium findings resolved at 5fb9e4a; strict build passes. Nit: `DES_STATUS_OUTPUT` has a stray capital after a semicolon ("; The summary"). | 5fb9e4aa2c9f9b6ed36b4cb72fdb962c79b597b2 |
