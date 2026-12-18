from probe import check_url
from triage import check_status
from state_ddb import should_alert

URLS = [
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/500",
]

def handler(event, context):
    out = []
    for u in URLS:
        r = check_url(u)
        s = check_status(r)
        a = should_alert(u, s)
        out.append({"url": u, "status": s, "ms": r["ms"], "alert": a})
    return {"statusCode": 200, "body": out}
