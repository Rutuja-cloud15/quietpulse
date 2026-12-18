def check_status(data):
    if not data["up"]:
        return "DOWN"
    if data["ms"] > 1500:
        return "SLOW"
    return "OK"
