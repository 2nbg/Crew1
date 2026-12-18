"""Plain-text status report (DES_STATUS_OUTPUT)."""
from __future__ import annotations

from .errors import RetrievalError

NOT_PROVIDED = "not provided"


def opening_state(opening_times) -> str:
    """First matching rule on openingTimes; anything else is not provided."""
    if not isinstance(opening_times, dict):
        return NOT_PROVIDED
    if opening_times.get("twentyFourSeven") is True:
        return "open"
    if opening_times.get("nextClosingTime"):
        return "open"
    if opening_times.get("nextOpeningTime"):
        return "closed"
    return NOT_PROVIDED


def _text(value) -> str:
    return NOT_PROVIDED if value is None or value == "" else str(value)


def _provider_counts_line(station, free, total):
    available = station.get("availableChargePoints")
    number = station.get("numberOfChargePoints")
    if (available is None or available == free) and (number is None or number == total):
        return None
    if available is not None and number is not None:
        return "provider reported: %s of %s" % (available, number)
    if available is not None:
        return "provider reported: %s available" % available
    return "provider reported: %s total" % number


def format_report(station) -> str:
    """Build the whole report; raises RetrievalError so no partial output follows."""
    points = station.get("chargePoints")
    if not isinstance(points, list) or not all(isinstance(p, dict) for p in points):
        raise RetrievalError(
            "The station data has no usable chargePoints list. "
            "The unofficial API may have changed; retry later."
        )
    free = sum(1 for p in points if p.get("status") == "AVAILABLE")
    lines = [
        "address: %s" % _text(station.get("shortAddress")),
        "opening: %s" % opening_state(station.get("openingTimes")),
        "available: %d of %d" % (free, len(points)),
    ]
    extra = _provider_counts_line(station, free, len(points))
    if extra:
        lines.append(extra)
    lines.extend("%s  %s" % (_text(p.get("evseId")), _text(p.get("status"))) for p in points)
    return "\n".join(lines) + "\n"
