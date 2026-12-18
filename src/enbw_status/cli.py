"""Command-line entry point and failure reporting (REQ_CLI_ERRORS, DES_FAILURE_MAPPING)."""
from __future__ import annotations

import argparse
import sys

from .client import Client, read_api_key
from .errors import StationError, UsageError
from .lookup import DEFAULT_RADIUS_KM, classify, resolve_station
from .report import format_report


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise UsageError("%s. Run with --help for usage." % message)


def _build_parser():
    parser = _Parser(
        prog="enbw-status",
        description=(
            "Show availability of an EnBW charging station. Uses the unofficial EnBW API; "
            "the subscription key is read from ENBW_API_KEY."
        ),
    )
    parser.add_argument("identifier", help="station number, or EVSE ID such as DE*811*E179D02F2")
    parser.add_argument("--near", metavar="LAT,LON", help="search centre; needed for an EVSE ID")
    parser.add_argument("--radius-km", type=float, default=DEFAULT_RADIUS_KM,
                        help="search radius for --near (default %(default)g)")
    return parser


def _parse_near(text):
    try:
        lat, lon = (float(part) for part in text.split(","))
    except ValueError:
        raise UsageError("--near must be LAT,LON as decimal degrees. Run with --help for usage.") from None
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise UsageError("--near is outside valid coordinates. Run with --help for usage.")
    return lat, lon


def run(argv, environ=None) -> str:
    """Return the report text or raise StationError."""
    args = _build_parser().parse_args(argv)
    near = _parse_near(args.near) if args.near else None
    if not args.radius_km > 0:
        raise UsageError("--radius-km must be greater than 0. Run with --help for usage.")
    classify(args.identifier)
    client = Client(read_api_key(environ))
    station = resolve_station(client, args.identifier, near, args.radius_km)
    return format_report(station)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    try:
        report = run(argv)
    except SystemExit as exc:  # --help
        return exc.code or 0
    except StationError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return exc.exit_code
    sys.stdout.write(report)
    return 0
