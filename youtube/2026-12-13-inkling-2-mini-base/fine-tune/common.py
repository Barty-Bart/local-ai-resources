"""Shared by train.py and ask.py: where the model is, the chat layout, loading and generating."""
import os, sys, json, time
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.environ.get("MODEL", os.path.join(HERE, "model"))   # the folder you downloaded the model into
if not os.path.exists(os.path.join(MODEL, "tokenizer.json")):
    sys.exit(f"No model in {MODEL}\nDownload it first:  hf download thinkingmachines/Inkling-2-Mini-Base --local-dir model")
os.environ.setdefault("HF_HUB_OFFLINE", "1")                   # everything after the download runs offline
import torch
from transformers import AutoModelForImageTextToText, PreTrainedTokenizerFast

TOK = {"user": "<|message_user|>", "assistant": "<|message_model|>", "system": "<|message_system|>"}
END = "<|end_message|>"; STOP = "<|content_model_end_sampling|>"

def tokenizer(): return PreTrainedTokenizerFast.from_pretrained(MODEL)

def load():
    t = time.time()
    m = AutoModelForImageTextToText.from_pretrained(MODEL, dtype=torch.bfloat16, device_map={"": 0})
    print(f"loaded in {time.time()-t:.0f}s, {torch.cuda.memory_allocated()/2**30:.1f} GiB on GPU", flush=True); return m

def turn(role, text): return f"{TOK[role]}<|content_text|>{text}{END}"

def chat_prompt(p, system=None):   # same layout as the official Inkling 2 Mini template, thinking off
    s = turn("system", system) if system else ""
    return s + turn("system", "Thinking effort level: 0") + turn("user", p) + TOK["assistant"] + "<|content_text|>"

@torch.no_grad()
def gen(m, tk, text, n=120, sample=False, seed=0):
    torch.manual_seed(seed); ids = tk(text, add_special_tokens=False, return_tensors="pt").to("cuda")
    stop = [tk.convert_tokens_to_ids(x) for x in (END, STOP, "<|endoftext|>")]
    kw = dict(do_sample=True, temperature=1.0) if sample else dict(do_sample=False)
    o = m.generate(**ids, max_new_tokens=n, eos_token_id=stop, pad_token_id=199998, **kw)
    return tk.decode(o[0, ids["input_ids"].shape[1]:], skip_special_tokens=False)
