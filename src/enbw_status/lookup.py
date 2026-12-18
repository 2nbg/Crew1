"""Identifier classification and station resolution (DES_STATION_LOOKUP)."""
from __future__ import annotations

import math
import re
import time

from .client import REQUEST_TIMEOUT_S
from .errors import NotFoundError, RetrievalError, UsageError

KM_PER_DEGREE = 111.0
MAX_CANDIDATES = 50
RESOLUTION_DEADLINE_S = 60.0
DEFAULT_RADIUS_KM = 5.0

_EVSE_PATTERN = re.compile(r"^[A-Z]{2}\*[A-Z0-9]{3}\*E[A-Z0-9*]+$")


def classify(identifier: str):
    """Return ("station", id) or ("evse", normalised EVSE ID); else a usage error."""
    value = identifier.strip()
    if value.isascii() and value.isdigit():
        return "station", value
    upper = value.upper()
    if _EVSE_PATTERN.match(upper):
        return "evse", upper
    raise UsageError(
        "'%s' is neither a station number nor an EVSE ID such as DE*811*E179D02F2. "
        "Pass digits or an EVSE ID." % identifier
    )


def fetch_station(client, station_id, timeout: float = REQUEST_TIMEOUT_S):
    payload = client.get_json("/chargestations/%s" % station_id, timeout=timeout)
    if not isinstance(payload, dict):
        raise RetrievalError(
            "Station %s has an unexpected data shape. The unofficial API may have changed; retry later."
            % station_id
        )
    return payload


def _distance_km(lat1, lon1, lat2, lon2):
    dlat = (lat2 - lat1) * KM_PER_DEGREE
    dlon = (lon2 - lon1) * KM_PER_DEGREE * math.cos(math.radians((lat1 + lat2) / 2))
    return math.hypot(dlat, dlon)


def _candidates(client, near, radius_km, timeout):
    lat, lon = near
    # The box divides km by 111 for longitude too, so it is wider than the radius on purpose.
    delta = radius_km / KM_PER_DEGREE
    listing = client.get_json(
        "/chargestations",
        params={
            "fromLat": lat - delta,
            "toLat": lat + delta,
            "fromLon": lon - delta,
            "toLon": lon + delta,
            "grouping": "false",
            "groupingDivisor": 15,
        },
        timeout=timeout,
    )
    if not isinstance(listing, list):
        raise RetrievalError(
            "The station list has an unexpected data shape. The unofficial API may have changed; retry later."
        )
    ranked = []
    for entry in listing:
        try:
            station_id = entry["stationId"]
            distance = _distance_km(lat, lon, float(entry["lat"]), float(entry["lon"]))
        except (KeyError, TypeError, ValueError):
            continue
        ranked.append((distance, station_id))
    ranked.sort(key=lambda item: item[0])
    return [station_id for _, station_id in ranked[:MAX_CANDIDATES]]


def resolve_station(client, identifier, near=None, radius_km=DEFAULT_RADIUS_KM,
                    clock=time.monotonic, deadline_s=RESOLUTION_DEADLINE_S):
    """Return the station payload for a station number or an EVSE ID."""
    kind, value = classify(identifier)
    if kind == "station":
        return fetch_station(client, value)
    if near is None:
        raise NotFoundError(
            "%s is an EVSE ID and cannot be used as a station number; no station lookup by EVSE ID is "
            "known. Pass --near LAT,LON (with optional --radius-km) to search around the station, "
            "or pass the station number." % value
        )
    start = clock()

    def remaining():
        left = deadline_s - (clock() - start)
        if left <= 0:
            raise RetrievalError(
                "Resolving %s exceeded %d s. Narrow --radius-km or pass the station number."
                % (value, deadline_s)
            )
        return min(REQUEST_TIMEOUT_S, left)

    for station_id in _candidates(client, near, radius_km, remaining()):
        try:
            station = fetch_station(client, station_id, timeout=remaining())
        except NotFoundError:
            continue
        points = station.get("chargePoints")
        if isinstance(points, list) and any(
            isinstance(p, dict) and str(p.get("evseId", "")).upper() == value for p in points
        ):
            return station
    raise NotFoundError(
        "No station within %g km of %s,%s lists %s. Widen --radius-km, change --near, "
        "or pass the station number." % (radius_km, near[0], near[1], value)
    )
