"""
Simple benchmark: send N sequential requests (measure p50,p90,p99),
and M concurrent requests to measure throughput.
"""
import time
import requests
from concurrent.futures import ThreadPoolExecutor

URL = "http://localhost:7860/generate"
PROMPT = "写一段 30 字的中文鼓励话语。"

def single_request():
    t0 = time.time()
    r = requests.post(URL, json={"prompt": PROMPT, "max_tokens": 64}, timeout=30)
    return time.time() - t0, r.json()

def seq_benchmark(n=20):
    latencies = []
    for _ in range(n):
        l, _ = single_request()
        latencies.append(l)
    latencies.sort()
    return {"p50": latencies[int(0.5*n)], "p90": latencies[int(0.9*n)], "p99": latencies[min(n-1,int(0.99*n))], "mean": sum(latencies)/n}

def concurrent_benchmark(concurrency=8, total=100):
    with ThreadPoolExecutor(max_workers=concurrency) as ex:
        futures = [ex.submit(single_request) for _ in range(total)]
        results = [f.result()[0] for f in futures]
    t_total = sum(results)
    return {"throughput_qps": total / t_total, "mean_latency": sum(results)/len(results)}

if __name__ == "__main__":
    print("Sequential:", seq_benchmark(30))
    print("Concurrent:", concurrent_benchmark(concurrency=8, total=80))