from probe import check_url
from triage import check_status
from state import should_alert

URLS = [
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/500",
]

for url in URLS:
    res = check_url(url)
    status = check_status(res)
    alert = should_alert(url, status)
    print(url, status, res["ms"], "ALERT=" + str(alert))
