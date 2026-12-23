"""Contract check: does the sandbox API still behave as the agent expects?

This tests the API only. It does not test the voice agent.
"""
import json
import statistics
import time
import urllib.error
import urllib.parse
import urllib.request

from build_tools import BASE, load_key


def call(method, path, params, key=None):
    url, data = f"{BASE}/{path}", None
    if method == "GET":
        url += "?" + urllib.parse.urlencode(params)
    else:
        data = json.dumps(params).encode()
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {key or load_key()}",
        "Content-Type": "application/json", "User-Agent": "contract-check"})
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            status, body = r.status, json.load(r)
    except urllib.error.HTTPError as e:
        status, body = e.code, json.load(e)
    return status, body, (time.perf_counter() - start) * 1000


# label, method, path, params, expected status, expected fields, key override
CASES = [
    ("verify ok", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Sharma"}, 200, {"status": "cancelled"}, None),
    ("spaced PNR", "GET", "bookings", {"pnr": "S B 7 K 2 P", "last_name": "sharma"}, 200, {"pnr": "SB7K2P"}, None),
    ("full name rejected", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Neha Sharma"}, 404, {"error": "BOOKING_NOT_FOUND"}, None),
    ("wrong name", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Kumar"}, 404, {"error": "BOOKING_NOT_FOUND"}, None),
    ("unknown PNR", "GET", "bookings", {"pnr": "SB0000", "last_name": "Sharma"}, 404, {"error": "BOOKING_NOT_FOUND"}, None),
    ("missing name", "GET", "bookings", {"pnr": "SB7K2P"}, 422, {"field": "last_name"}, None),
    ("wrong key", "GET", "bookings", {"pnr": "SB7K2P", "last_name": "Sharma"}, 401, {"error": "UNAUTHORIZED"}, "wrong"),
    ("rebook OPT-1", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-1"}, 200, {"seat": "14C"}, None),
    ("rebook OPT-3", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-3"}, 200, {"seat": "8D"}, None),
    ("full option", "POST", "rebook", {"pnr": "SB8M4Q", "option_id": "OPT-1"}, 409, {"available": ["OPT-2"]}, None),
    ("unknown option", "POST", "rebook", {"pnr": "SB7K2P", "option_id": "OPT-9"}, 404, {"error": "OPTION_NOT_FOUND"}, None),
    ("refund", "POST", "refund", {"pnr": "SB3D6W"}, 200, {"refund_id": "RF-9698", "amount_inr": 8120}, None),
]

if __name__ == "__main__":
    passed, times = 0, []
    for label, method, path, params, want, fields, key in CASES:
        status, body, ms = call(method, path, params, key)
        ok = status == want and all(body.get(k) == v for k, v in fields.items())
        passed += ok
        times.append(ms)
        print(f"{'PASS' if ok else 'FAIL'}  {label:20} {status}  {ms:5.0f} ms")
    print(f"\n{passed}/{len(CASES)} passed. API time: median {statistics.median(times):.0f} ms, worst {max(times):.0f} ms")
    raise SystemExit(passed != len(CASES))
