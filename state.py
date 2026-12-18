import json, os

FILE = "state.json"

def load_state():
    if not os.path.exists(FILE):
        return {}
    with open(FILE) as f:
        return json.load(f)

def should_alert(url, status):
    data = load_state()
    prev = data.get(url)
    data[url] = status
    with open(FILE, "w") as f:
        json.dump(data, f)
    return status != "OK" and status != prev
