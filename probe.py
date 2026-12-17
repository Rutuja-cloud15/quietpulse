import time
import requests


def check_url(url, timeout=4):
    t0 = time.perf_counter()
    try:
        r = requests.get(url, timeout=timeout)
        ms = round((time.perf_counter() - t0) * 1000, 1)
        return {"url": url, "up": r.status_code < 400, "code": r.status_code, "ms": ms, "err": None}
    except requests.RequestException as e:
        ms = round((time.perf_counter() - t0) * 1000, 1)
        return {"url": url, "up": False, "code": None, "ms": ms, "err": type(e).__name__}


if __name__ == "__main__":
    print(check_url("https://httpbin.org/status/200"))
    print(check_url("https://httpbin.org/status/500"))
