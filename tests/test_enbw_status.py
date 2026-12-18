"""Verifies VC_CLI_REPORT, VC_CLI_IDENTIFIER, VC_CLI_CREDENTIALS, VC_CLI_ERRORS."""
import contextlib
import io
import json
import socket
import unittest
import urllib.error
from unittest import mock

from enbw_status import cli, client as client_module
from enbw_status.errors import CredentialsError, NotFoundError, RetrievalError, UsageError
from enbw_status.lookup import classify, resolve_station
from enbw_status.report import format_report, opening_state

SENTINEL = "SENTINEL-KEY-0123"
EVSE = "DE*811*E179D02F2"


def station(evse_ids, **extra):
    data = {"shortAddress": "Main St 1", "chargePoints": [{"evseId": e, "status": s} for e, s in evse_ids]}
    data.update(extra)
    return data


class FakeClient:
    def __init__(self, listing, stations):
        self.listing, self.stations, self.calls = listing, stations, []

    def get_json(self, path, params=None, timeout=15):
        self.calls.append(path)
        if path == "/chargestations":
            return self.listing
        try:
            return self.stations[path.rsplit("/", 1)[1]]
        except KeyError:
            raise NotFoundError("missing")


class ReportTest(unittest.TestCase):
    def test_counts_statuses_and_provider_difference(self):
        text = format_report(station([("A", "AVAILABLE"), ("B", "OUT_OF_SERVICE"), ("C", "CHARGING")],
                                     availableChargePoints=3, numberOfChargePoints=3,
                                     openingTimes={"twentyFourSeven": True}))
        self.assertIn("available: 1 of 3", text)
        self.assertIn("provider reported: 3 of 3", text)
        self.assertIn("B  OUT_OF_SERVICE", text)
        self.assertIn("opening: open", text)

    def test_omitted_fields_not_provided(self):
        text = format_report({"chargePoints": [{"status": "AVAILABLE"}]})
        self.assertIn("address: not provided", text)
        self.assertIn("not provided  AVAILABLE", text)
        self.assertNotIn("provider reported", text)

    def test_opening_state_rules(self):
        self.assertEqual(opening_state({"twentyFourSeven": True}), "open")
        self.assertEqual(opening_state({"nextClosingTime": "t"}), "open")
        self.assertEqual(opening_state({"nextOpeningTime": "t"}), "closed")
        self.assertEqual(opening_state({}), "not provided")
        self.assertEqual(opening_state(None), "not provided")

    def test_wrong_shape(self):
        with self.assertRaises(RetrievalError):
            format_report({"chargePoints": "x"})


class IdentifierTest(unittest.TestCase):
    def test_classify(self):
        self.assertEqual(classify("12345"), ("station", "12345"))
        self.assertEqual(classify(EVSE.lower()), ("evse", EVSE))
        for bad in ("", "abc", "DE*811", "12a"):
            with self.assertRaises(UsageError):
                classify(bad)

    def test_evse_matches_right_station(self):
        fake = FakeClient(
            [{"stationId": 1, "lat": 48.0, "lon": 9.0}, {"stationId": 2, "lat": 48.01, "lon": 9.0}],
            {"1": station([("DE*811*EOTHER", "AVAILABLE")]), "2": station([(EVSE, "AVAILABLE")])},
        )
        found = resolve_station(fake, EVSE, near=(48.0, 9.0))
        self.assertEqual(found["chargePoints"][0]["evseId"], EVSE)

    def test_evse_never_used_as_station_id(self):
        fake = FakeClient([], {})
        with self.assertRaises(NotFoundError):
            resolve_station(fake, EVSE)
        with self.assertRaises(NotFoundError):
            resolve_station(fake, EVSE, near=(48.0, 9.0))
        self.assertTrue(all(EVSE not in c for c in fake.calls))

    def test_deadline(self):
        ticks = iter([0, 0, 100, 100, 100])
        fake = FakeClient([{"stationId": 1, "lat": 1, "lon": 1}], {"1": station([])})
        with self.assertRaises(RetrievalError):
            resolve_station(fake, EVSE, near=(1, 1), clock=lambda: next(ticks))


class _Response(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def http_error(code):
    return urllib.error.HTTPError("u", code, "m", {}, None)


class FailureTest(unittest.TestCase):
    def run_cli(self, argv, env, side_effect=None, body=b"{}"):
        out, err = io.StringIO(), io.StringIO()
        patched = mock.patch.object(
            client_module.urllib.request, "urlopen",
            side_effect=side_effect, return_value=_Response(body))
        with patched, mock.patch.dict(client_module.os.environ, env, clear=True), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(argv)
        return code, out.getvalue(), err.getvalue()

    def check(self, code, expected, out, err):
        self.assertEqual(code, expected)
        self.assertEqual(out, "")
        self.assertEqual(len(err.strip().splitlines()), 1)
        self.assertNotIn(SENTINEL, err)

    def test_failure_classes(self):
        env = {"ENBW_API_KEY": SENTINEL}
        cases = [
            (["bad id"], env, None, b"{}", 2),
            (["12345"], {}, None, b"{}", 3),
            (["12345"], env, http_error(401), b"{}", 3),
            (["12345"], env, http_error(403), b"{}", 3),
            (["12345"], env, http_error(404), b"{}", 4),
            ([EVSE], env, None, b"{}", 4),
            (["12345"], env, http_error(500), b"{}", 5),
            (["12345"], env, socket.timeout("timed out"), b"{}", 5),
            (["12345"], env, urllib.error.URLError(ConnectionRefusedError()), b"{}", 5),
            (["12345"], env, None, b"not json", 5),
            (["12345"], env, None, b"[1]", 5),
            (["12345"], env, None, b'{"chargePoints": 1}', 5),
        ]
        for argv, e, effect, body, expected in cases:
            with self.subTest(argv=argv, expected=expected, body=body):
                code, out, err = self.run_cli(argv, e, effect, body)
                self.check(code, expected, out, err)

    def test_missing_key_sends_no_request(self):
        with mock.patch.object(client_module.urllib.request, "urlopen") as urlopen:
            with self.assertRaises(CredentialsError):
                client_module.read_api_key({})
            urlopen.assert_not_called()

    def test_success_does_not_print_key(self):
        body = json.dumps(station([(EVSE, "AVAILABLE")])).encode()
        code, out, err = self.run_cli(["12345"], {"ENBW_API_KEY": SENTINEL}, body=body)
        self.assertEqual(code, 0)
        self.assertIn("available: 1 of 1", out)
        self.assertNotIn(SENTINEL, out + err)


if __name__ == "__main__":
    unittest.main()
