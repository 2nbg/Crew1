"""HTTP client for the unofficial EnBW e-mobility API (REQ_CLI_CREDENTIALS)."""
from __future__ import annotations

import http.client
import json
import os
import urllib.error
import urllib.parse
import urllib.request

from .errors import CredentialsError, NotFoundError, RetrievalError

API_BASE = "https://api.emp.emob-enbw.com/emobility-public-api/api/v1"
KEY_VARIABLE = "ENBW_API_KEY"
REQUEST_TIMEOUT_S = 15.0

_KEY_HELP = (
    "The EnBW API is unofficial and needs a subscription key that EnBW does not "
    "issue to users; set %s to a key you are authorized to use." % KEY_VARIABLE
)


def read_api_key(environ=None) -> str:
    """Return the key from the environment; fail before any request if absent."""
    key = (environ if environ is not None else os.environ).get(KEY_VARIABLE, "").strip()
    if not key:
        raise CredentialsError("%s is not set. %s" % (KEY_VARIABLE, _KEY_HELP))
    return key


class Client:
    def __init__(self, api_key: str, base_url: str = API_BASE):
        self._api_key = api_key
        self._base_url = base_url

    def get_json(self, path: str, params=None, timeout: float = REQUEST_TIMEOUT_S):
        """GET a JSON document; failures map to the classes of DES_FAILURE_MAPPING.

        Messages use only the path and failure class, never request headers.
        """
        url = self._base_url + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        request = urllib.request.Request(
            url,
            headers={"Ocp-Apim-Subscription-Key": self._api_key, "Accept": "application/json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                body = response.read()
        except urllib.error.HTTPError as exc:
            raise self._http_failure(path, exc.code) from None
        except urllib.error.URLError as exc:
            raise RetrievalError(
                "Could not reach the EnBW API for %s (%s). Check the network connection and retry."
                % (path, _reason(exc.reason))
            ) from None
        except (OSError, http.client.HTTPException) as exc:
            raise RetrievalError(
                "Request for %s failed (%s). Check the network connection and retry."
                % (path, type(exc).__name__)
            ) from None
        try:
            return json.loads(body.decode("utf-8"))
        except ValueError:
            raise RetrievalError(
                "The EnBW API answered %s with data that is not JSON. "
                "The unofficial API may have changed; retry later." % path
            ) from None

    @staticmethod
    def _http_failure(path: str, code: int):
        if code in (401, 403):
            return CredentialsError(
                "The EnBW API rejected the key (HTTP %d) for %s. %s" % (code, path, _KEY_HELP)
            )
        if code == 404:
            return NotFoundError("The EnBW API has no resource %s (HTTP 404). Check the identifier." % path)
        return RetrievalError(
            "The EnBW API answered %s with HTTP %d. Retry later." % (path, code)
        )


def _reason(reason) -> str:
    if isinstance(reason, TimeoutError) or "timed out" in str(reason):
        return "timeout"
    return type(reason).__name__
