"""Ask the model the questions in tests.json.
python ask.py before   the raw model (writes before.json)
python ask.py after    the same model with your adapter from the lora folder (writes after.json)"""
import sys
if len(sys.argv) < 2 or sys.argv[1] not in ("before", "after"): sys.exit(__doc__)
from common import *
mode = sys.argv[1]; tk = tokenizer(); m = load()
if mode == "after":
    from peft import PeftModel; m = PeftModel.from_pretrained(m, f"{HERE}/lora")
m.eval(); out = []
for t in json.load(open(f"{HERE}/tests.json", encoding="utf-8")):
    r = dict(t)
    if mode == "before":   # the raw model has no chat format, so also ask it as plain text, three times
        r["raw"] = [gen(m, tk, ((t["system"]+"\n\n") if t["system"] else "")+t["prompt"], sample=True, seed=s) for s in (0, 1, 2)]
    r["chat"] = gen(m, tk, chat_prompt(t["prompt"], t["system"])); out.append(r)
    print("\nQ:", t["prompt"]); [print(f"  raw{i}:", repr(x)) for i, x in enumerate(r.get("raw", []))]; print("  chat:", repr(r["chat"]), flush=True)
json.dump(out, open(f"{HERE}/{mode}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"peak {torch.cuda.max_memory_allocated()/2**30:.1f} GiB")
