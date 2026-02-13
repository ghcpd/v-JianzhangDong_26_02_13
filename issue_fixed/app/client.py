import httpx
from tenacity import retry, stop_after_attempt


@retry(stop=stop_after_attempt(3))
def fetch_status():
    with httpx.Client(timeout=2.0) as client:
        r = client.get("https://httpbin.org/status/200")
        return r.status_code
