"""Train a small LoRA adapter on train.jsonl and save it in the lora folder.
python train.py --check      read the data and count tokens, then stop (no GPU needed)
python train.py              train for 2 passes, like my runs 2 and 3
python train.py --epochs 3   train for 3 passes, like my run 1"""
import argparse, re
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("--check", action="store_true"); a.add_argument("--epochs", type=int, default=2); a = a.parse_args()
from common import *
tk = tokenizer(); rows = []
enc = lambda s: tk(s, add_special_tokens=False).input_ids
for l in open(f"{HERE}/train.jsonl", encoding="utf-8"):
    if not l.strip(): continue
    ids = []; lab = []; effort = False
    for x in json.loads(l)["messages"]:
        if not effort and x["role"] != "system":
            e = enc(turn("system", "Thinking effort level: 0")); ids += e; lab += [-100]*len(e); effort = True
        if x["role"] == "assistant":   # learn only from the replies; -100 means "don't grade this part"
            h = enc(TOK["assistant"]+"<|content_text|>"); b = enc(x["content"]+END+STOP)
            ids += h+b; lab += [-100]*len(h)+b
        else:
            b = enc(turn(x["role"], x["content"])); ids += b; lab += [-100]*len(b)
    rows.append({"input_ids": ids, "labels": lab, "attention_mask": [1]*len(ids)})
total = sum(len(r["input_ids"]) for r in rows)
print(f"{len(rows)} examples, longest {max(len(r['input_ids']) for r in rows)} tokens, {total:,} tokens per pass, {total*a.epochs:,} over {a.epochs} passes")
if a.check: raise SystemExit

from peft import LoraConfig, get_peft_model
from datasets import Dataset
from trl import SFTTrainer, SFTConfig
m = load()
# The attention layers get a LoRA. weight_proj is left out: adapters on it save but don't load back.
names = [n for n, x in m.named_modules() if isinstance(x, torch.nn.Linear) and "language_model" in n
         and re.search(r"attn|attention", n) and not re.search(r"gate|vision|rel|weight_proj", n)]
assert names, "no attention layers matched"
print(len(names), "layers get a LoRA")
m = get_peft_model(m, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, target_modules=names, task_type="CAUSAL_LM")); m.print_trainable_parameters()
tr = SFTTrainer(model=m, processing_class=tk, train_dataset=Dataset.from_list(rows), args=SFTConfig(
    output_dir=f"{HERE}/runs", per_device_train_batch_size=1, gradient_accumulation_steps=4, num_train_epochs=a.epochs,
    learning_rate=2e-4, warmup_steps=5, lr_scheduler_type="linear", logging_steps=1, bf16=True,
    gradient_checkpointing=True, gradient_checkpointing_kwargs={"use_reentrant": False},
    save_strategy="no", report_to="none", max_length=None, seed=7, dataset_kwargs={"skip_prepare_dataset": True}))
s = tr.train(); print(s.metrics); print(f"peak {torch.cuda.max_memory_allocated()/2**30:.1f} GiB")
m.save_pretrained(f"{HERE}/lora"); json.dump(tr.state.log_history, open(f"{HERE}/loss.json", "w"), indent=1); print("SAVED in the lora folder")
