"""AWS Lambda proxy for a Home Assistant Alexa Smart Home skill.

It forwards each Alexa directive to Home Assistant's /api/alexa/smart_home
endpoint, using the bearer token that Alexa supplies from account linking.
Home Assistant does all the real work; this is just a thin relay.

Setup:
  - Runtime: Python 3.12
  - Environment variable: BASE_URL = https://your-ha-url   (no trailing slash)
  - Optional env var: DEBUG = True   (verbose CloudWatch logging; do NOT leave on)
  - Trigger: Alexa Smart Home, with your skill's Skill ID
"""

import json
import logging
import os
import urllib3

_debug = os.environ.get("DEBUG", "").lower() in ("1", "true", "yes")
_logger = logging.getLogger()
_logger.setLevel(logging.DEBUG if _debug else logging.INFO)

BASE_URL = os.environ.get("BASE_URL")
assert BASE_URL, "Set the BASE_URL environment variable to your public HA URL."
BASE_URL = BASE_URL.rstrip("/")

_http = urllib3.PoolManager(
    cert_reqs="CERT_REQUIRED",  # require a valid TLS certificate
    timeout=urllib3.Timeout(connect=2.0, read=10.0),
)


def lambda_handler(event, context):
    if _debug:
        _logger.debug("Directive:\n%s", json.dumps(event, indent=2))

    directive = event.get("directive")
    assert directive is not None, "Malformed request — missing 'directive'."
    assert (
        directive.get("header", {}).get("payloadVersion") == "3"
    ), "Only Smart Home API payloadVersion 3 is supported."

    # The bearer token can live in a few places depending on the directive type.
    scope = directive.get("endpoint", {}).get("scope")
    if scope is None:
        scope = directive.get("payload", {}).get("grantee")
    if scope is None:
        scope = directive.get("payload", {}).get("scope")
    assert scope is not None, "Malformed request — missing endpoint.scope."
    assert scope.get("type") == "BearerToken", "Only BearerToken is supported."

    token = scope.get("token")
    if token is None and _debug:
        # Debug-only fallback so you can test without account linking.
        token = os.environ.get("LONG_LIVED_ACCESS_TOKEN")

    response = _http.request(
        "POST",
        f"{BASE_URL}/api/alexa/smart_home",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        body=json.dumps(event).encode("utf-8"),
    )

    if response.status >= 400:
        return {
            "event": {
                "payload": {
                    "type": "INVALID_AUTHORIZATION_CREDENTIAL"
                    if response.status in (401, 403)
                    else "INTERNAL_ERROR",
                    "message": response.data.decode("utf-8"),
                }
            }
        }

    return json.loads(response.data.decode("utf-8"))
