import time, requests
from concurrent.futures import ThreadPoolExecutor

def hit(_):
    start = time.time()
    try:
        ok = requests.get("http://127.0.0.1:8000", timeout=5).ok
    except requests.RequestException:
        ok = False
    return ok, time.time() - start

for n in (50, 200, 500):
    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(hit, range(n)))
    failed = sum(not ok for ok, _ in results)
    average = sum(t for _, t in results) / n
    print(n, "requests, failed:", failed, "average seconds:", round(average, 3))