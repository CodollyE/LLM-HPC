#!/usr/bin/env python3
"""
Simple concurrent bench client for HTTP server
Usage:
  python bench/bench_client.py --url http://localhost:8080/generate --concurrency 8 --total 100
"""
import argparse, requests, time
from concurrent.futures import ThreadPoolExecutor

def single(url, prompt):
    t0=time.time()
    r=requests.post(url, json={"prompt":prompt,"max_tokens":32}, timeout=30)
    return time.time()-t0, r.json()

def main(url, concurrency, total):
    PROMPT="写一段 30 字的中文鼓励话语。"
    with ThreadPoolExecutor(concurrency) as ex:
        futures=[ex.submit(single, url, PROMPT) for _ in range(total)]
        res=[f.result()[0] for f in futures]
    res.sort()
    n=len(res)
    print("p50", res[int(0.5*n)], "p90", res[int(0.9*n)], "mean", sum(res)/n)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--url", required=True)
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--total", type=int, default=50)
    args=p.parse_args()
    main(args.url, args.concurrency, args.total)