# Charging Station Status CLI

A command-line program that reports the availability of an EnBW charging
station. Contract: `.syspilot/change-charging-station-cli.md`.

## Source and boundary

The program reads the EnBW e-mobility public API (`API_BASE`
`https://api.emp.emob-enbw.com/emobility-public-api/api/v1`) as observed in the
Home Assistant integration
[enbw_chargestations](https://github.com/mKenfenheuer/enbw_chargestations)
(`api.py`, `binary_sensor.py`, `config_flow.py` at commit
`f8bcb3cfa6188bbb1d20f39819b624e0d91bc9c8`). That interface is not an official
or documented EnBW API; it can change or reject access without notice, and the
program is not affiliated with EnBW.

Facts taken from the source, which the Developer re-verifies against the live API:

- `GET {API_BASE}/chargestations/{stationId}` returns one station. `stationId`
  is a number; the payload holds `availableChargePoints`, `numberOfChargePoints`,
  `shortAddress`, `openingTimes` and `chargePoints[]`.
- Each `chargePoints[]` entry has `evseId`, `status` (`AVAILABLE`,
  `OUT_OF_SERVICE`, others) and `connectors[]`.
- `GET {API_BASE}/chargestations?fromLat&toLat&fromLon&toLon&grouping=false&groupingDivisor=15`
  lists stations in a bounding box; entries carry `stationId`, `lat`, `lon`.
- Access needs the header `Ocp-Apim-Subscription-Key`. The key is not issued to
  users; the source obtains it from the browser's network tools on the EnBW
  station finder. 401 and 403 mean the key is rejected.

The requested identifier `DE*811*E179D02F2` has the shape of an EVSE ID, which
the payload carries as `chargePoints[].evseId`. It is not a `stationId`. No
station lookup by EVSE ID appears in the source.

```{root} Graph Root
:id: ROOT_SYSPILOT_TRY
:status: approved
```

```{story} Check charging station availability from a terminal
:id: US_STATION_STATUS_CLI
:status: approved
:tracked_by: ROOT_SYSPILOT_TRY
:rationale: A driver decides whether to use a station from its current availability, without opening a browser or a mobile app.

As a driver I retrieve the availability status of an EnBW charging station from a command line so that I can decide whether to use it.
```

## Requirements

```{req} Report station and charge point availability
:id: REQ_CLI_STATUS_REPORT
:status: approved
:implements: US_STATION_STATUS_CLI
:realized_by: src/enbw_status/report.py

For a resolved station the program shall print the station address, the number of available and total charge points counted from the listed charge points (and the provider's own counts when they differ), and for each charge point its `evseId` and the provider status verbatim, plus the opening state when the provider gives it. A field the provider omits shall be shown as not provided, never as a default value. The program shall not report charging-session progress.
```

```{req} Accept a station number or an EVSE ID
:id: REQ_CLI_IDENTIFIER
:status: approved
:implements: US_STATION_STATUS_CLI
:realized_by: src/enbw_status/lookup.py

The program shall take one identifier. A numeric identifier is a `stationId`. An identifier of EVSE ID shape (for example `DE*811*E179D02F2`) shall be mapped to the station whose `chargePoints[].evseId` equals it, or reported as not found. The program shall never use an EVSE ID as a `stationId`, nor the reverse.
```

```{req} Keep credentials out of source, documentation and output
:id: REQ_CLI_CREDENTIALS
:status: approved
:implements: US_STATION_STATUS_CLI
:realized_by: src/enbw_status/client.py

The program shall read the API key only from the environment variable `ENBW_API_KEY`. The key shall not appear in versioned files, documentation examples, command-line arguments, output, error messages or logs. A missing key shall be an explicit error before any request is sent.
```

```{req} Fail explicitly with an actionable message
:id: REQ_CLI_ERRORS
:status: approved
:implements: US_STATION_STATUS_CLI
:realized_by: src/enbw_status/cli.py

Every failure shall end the run with a non-zero exit code and one message on standard error naming the cause and the next action. The failure classes shall be distinguishable: usage, missing or rejected credentials, identifier not found, retrieval failure (network, timeout, HTTP error, unexpected payload). The program shall never print partial or guessed status after a failure.
```

## Detailed design

```{design} Station lookup and EVSE ID resolution
:id: DES_STATION_LOOKUP
:status: approved
:details: REQ_CLI_IDENTIFIER
:realized_by: src/enbw_status/lookup.py

Classify the identifier: all digits is a `stationId`; the pattern `^[A-Z]{2}\*[A-Z0-9]{3}\*E[A-Z0-9*]+$` (case-insensitive, normalised to upper case) is an EVSE ID; anything else is a usage error.

A `stationId` is fetched directly. An EVSE ID needs a station: the program takes a search area, `--near LAT,LON` with `--radius-km` (default 5), builds the bounding box with 1 degree = 111 km as the source does, lists stations, fetches each candidate's detail, and selects the one whose `chargePoints[].evseId` equals the identifier. At most 50 nearest candidates are fetched, bounding the request count, and the whole resolution has a 60 s deadline; exceeding it is a retrieval failure. As in the source, the box divides kilometres by 111 for longitude as well as latitude, so it is deliberately wider than the radius at German latitudes; the EVSE match, not the box, decides the result. No search area for an EVSE ID, or no match, is the "identifier not found" failure and the message names the `--near` and station-number alternatives.

Open point, decided by the Developer with an authorized key: if the live API offers a direct EVSE lookup, it replaces the search area and this design is amended through a Change. The EVSE-to-station mapping for `DE*811*E179D02F2` is recorded as observed, not assumed.
```

```{design} Status output format
:id: DES_STATUS_OUTPUT
:status: approved
:details: REQ_CLI_STATUS_REPORT
:realized_by: src/enbw_status/report.py

Plain text, one `key: value` line per station fact, then one line per charge point `evseId  status`. The provider status string is printed unchanged; The summary line counts charge points from `chargePoints[]`: free is the number with status `AVAILABLE` (the only status counted free), total is the list length. If the provider also gives `availableChargePoints` or `numberOfChargePoints` and either differs, an extra line `provider reported: X of Y` is printed beside the summary; a count the provider omits is not printed. Opening state is `open`, `closed` or `not provided`, by the first matching rule on `openingTimes`: `twentyFourSeven` true gives `open`; else `nextClosingTime` present gives `open`; else `nextOpeningTime` present gives `closed`; else, or when `openingTimes` is absent, `not provided`. Output goes to standard output only on success.
```

```{design} Failure classification and exit codes
:id: DES_FAILURE_MAPPING
:status: approved
:details: REQ_CLI_ERRORS
:realized_by: src/enbw_status/cli.py

Exit codes: 0 success, 2 usage, 3 credentials missing or rejected (HTTP 401/403), 4 identifier not found (HTTP 404 or no EVSE match), 5 retrieval failure (other HTTP error, network error, 15 s timeout, non-JSON or wrongly shaped payload). Messages are built from the failure class and request target only, never from request headers.
```

## Acceptance and verification

```{ac} Status shown for the requested station
:id: AC_STATUS_SHOWN
:status: approved
:validates: US_STATION_STATUS_CLI

Given a valid API key in `ENBW_API_KEY`, when the user runs the program for `DE*811*E179D02F2` with a search area that contains the station, then the user sees the station's availability and the status of each charge point. Open: the station's location, hence the search area, and the live EVSE lookup are unverified until the User supplies a key (see `DES_STATION_LOOKUP`).
```

```{ac} Failure explained
:id: AC_FAILURE_EXPLAINED
:status: approved
:validates: US_STATION_STATUS_CLI

Given no key, a rejected key, an unknown identifier or an unreachable provider, when the user runs the program, then the user sees what failed and what to do next, and no status data.
```

```{vc} Report content and format
:id: VC_CLI_REPORT
:status: approved
:verifies: REQ_CLI_STATUS_REPORT, DES_STATUS_OUTPUT

Against recorded provider payloads: counts, per-point statuses verbatim, omitted fields shown as not provided, opening state derivation for the three `openingTimes` shapes, and no session-progress output.
```

```{vc} Identifier mapping
:id: VC_CLI_IDENTIFIER
:status: approved
:verifies: REQ_CLI_IDENTIFIER, DES_STATION_LOOKUP

Classification of numeric, EVSE-shaped and invalid identifiers; EVSE match selects the right station among several candidates; EVSE ID is never sent as a `stationId`; no match and missing search area give "not found".
```

```{vc} Credential handling
:id: VC_CLI_CREDENTIALS
:status: approved
:verifies: REQ_CLI_CREDENTIALS

Missing key fails before any request; a sentinel key never appears in output, errors or logs on success and on every failure path; a repository scan finds no key-shaped value in versioned files.
```

```{vc} Failure classes
:id: VC_CLI_ERRORS
:status: approved
:verifies: REQ_CLI_ERRORS, DES_FAILURE_MAPPING

Each failure class (usage, 401, 403, 404, no EVSE match, 500, timeout, connection error, non-JSON, wrong shape) gives its exit code, one stderr message with cause and next action, and empty standard output.
```
