"""Calls every read route, plus contact and flow round trips, through the Python SDK against a
running API. Needs a disposable account's token. Run:
OPENPING_URL=http://localhost:8000 OPENPING_TOKEN=op_pat_... python tests/smoke.py"""

import json
import os
import re
from pathlib import Path

import openping

spec = json.loads((Path(__file__).parent.parent / "openapi.json").read_text())
config = openping.Configuration(host=os.environ["OPENPING_URL"], access_token=os.environ["OPENPING_TOKEN"])
results = []


def check(name, call, ok_statuses=()):
    try:
        value = call()
        results.append((name, "ok"))
        return value
    except openping.ApiException as error:
        # A route can rightly refuse (no WhatsApp connected locally); 401/403/422 means the SDK is wrong.
        results.append((name, "ok" if error.status in ok_statuses else f"FAIL {error.status} {error.body[:120]}"))


def api_for(tag):
    return getattr(openping, tag.capitalize() + "Api")(client)


with openping.ApiClient(config) as client:
    for path, operations in spec["paths"].items():
        get = operations.get("get")
        if get and "{" not in path and not path.endswith(".csv"):
            method = getattr(api_for(get["tags"][0]), get["operationId"])
            # The one required query parameter among the read routes.
            call = (lambda m=method: m(kind="image")) if path == "/flows/media" else method
            check(f"GET {path}", call, ok_statuses=(400, 409, 502, 503))

    contacts = api_for("contacts")
    phone = {"country_code": "91", "number": "9" + str(int.from_bytes(os.urandom(4)) % 10**9).zfill(9)}
    created = check("create_contact", lambda: contacts.create_contact({"name": "SDK Smoke", "phone": phone}))
    contact_id = (created or {}).get("contact", created or {}).get("id")
    if contact_id:
        check("opt_out_contact", lambda: contacts.opt_out_contact(contact_id))
        check("opt_in_contact", lambda: contacts.opt_in_contact(contact_id))

    flows = api_for("flows")
    flow = check("create_flow", lambda: flows.create_flow({"name": "SDK smoke", "graph": {"nodes": [
        {"id": "start", "type": "keyword_trigger", "position": {"x": 0, "y": 0}}]}}))
    flow_id = (flow or {}).get("flow", flow or {}).get("id")
    if flow_id:
        check("get_flow", lambda: flows.get_flow(flow_id))
        check("update_flow", lambda: flows.update_flow(flow_id, {"name": "SDK smoke renamed"}))
        check("delete_flow", lambda: flows.delete_flow(flow_id))

    listed = check("list_broadcasts", lambda: api_for("broadcasts").list_broadcasts(limit=1)) or {}
    for item in listed.get("broadcasts", [])[:1]:
        check("get_broadcast", lambda: api_for("broadcasts").get_broadcast(item["id"]))

bad = openping.Configuration(host=config.host, access_token="op_pat_wrong")
with openping.ApiClient(bad) as client:
    try:
        api_for("contacts").list_contacts()
        results.append(("wrong token refused", "FAIL got 200"))
    except openping.ApiException as error:
        results.append(("wrong token refused", "ok" if error.status == 401 else f"FAIL {error.status}"))

for name, outcome in results:
    print(f"{outcome:>4}  {name}" if outcome == "ok" else f"{outcome}  {name}")
failures = [r for r in results if r[1] != "ok"]
print(f"{len(results)} checks, {len(failures)} failure(s)")
raise SystemExit(1 if failures else 0)
