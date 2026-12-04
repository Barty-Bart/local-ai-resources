"""Speed test for any OpenAI-compatible server (Strata, LM Studio, llama.cpp).
  python3 bench.py http://127.0.0.1:47831 MODEL_NAME "label" 3
Prints the median time to first word and tokens a second for two fixed prompts."""
import json, sys, time, urllib.request, random, statistics
url, model, label, runs = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
P = {"question": ("Explain in plain words what a mixture-of-experts AI model is.", 256),
     "story": ("Write a short story about a lighthouse keeper who finds a robot on the beach.", 256)}
def one(prompt, maxt):
    body = {"model": model, "stream": True, "temperature": 0, "max_tokens": maxt,
            "stream_options": {"include_usage": True},
            "messages": [{"role": "user", "content": f"[{random.randint(0,10**9)}] {prompt}"}]}
    req = urllib.request.Request(url + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    t0 = time.time(); first = last = None; n = 0; usage = None
    with urllib.request.urlopen(req, timeout=900) as r:
        for line in r:
            line = line.decode().strip()
            if not line.startswith("data:") or line.endswith("[DONE]"): continue
            d = json.loads(line[5:])
            if d.get("usage"): usage = d["usage"]
            for c in d.get("choices", []):
                delta = c.get("delta", {})
                if delta.get("content") or delta.get("reasoning_content") or delta.get("reasoning"):
                    now = time.time(); first = first or now; last = now; n += 1
    if first is None: sys.exit("No text came back: check the address and the model name.")
    gen = (usage or {}).get("completion_tokens", n)
    return {"ttft": first - t0, "tok_s": (gen - 1) / (last - first) if last > first else 0, "gen": gen}
one("hi", 8)  # warm-up
out = {}
for k, (p, m) in P.items():
    rs = [one(p, m) for _ in range(runs)]
    out[k] = {"ttft_s": round(statistics.median(r["ttft"] for r in rs), 2),
              "tok_s": round(statistics.median(r["tok_s"] for r in rs), 1),
              "gen_tokens": rs[0]["gen"]}
print(json.dumps({"label": label, **out}))
