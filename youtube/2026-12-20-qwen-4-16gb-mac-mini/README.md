# Local AI on a 16GB Mac Mini… This Feels Different (Qwen 4)

Everything behind the **Qwen 4 (`Qwen4-35B-A3B`) on a base 16GB Apple M6 Mac mini** test suite: all **31 engines** attempted (including exact failure reasons for every engine that didn't load or timed out), the deep dive into the **2 winners** (Splash and Sushi), the **zero-code Splash 1.8.2 recipe** that hit **53.88 tok/s at 40K** and **43.36 tok/s at 100K**, SSD wear measurements, and the runnable 40K/100K benchmark files.

<img src="thumbnail.jpg" width="640">

## The Goal ("The Golden Four")

Run **`Qwen4-35B-A3B`** (4-bit, `~30 GiB` on disk including its 20.5B per-layer embedding lookup table) on a **completely stock 16GB M6 Mac mini** (256GB SSD, macOS 27.0, **zero macOS memory hacks**, **zero code edits** to Splash 1.8.2):

1. **4-bit quantization** (`UD-IQ4_XS` or equivalent 4-bit weights)
2. **40+ generated tokens/sec** on every test file
3. **40,000+ fresh input tokens** (zero cache reuse)
4. **100% ordered retrieval accuracy** (24/24 records in exact order + 3/3 hidden reference codes across 3 files = `72/72` records, `9/9` codes, temperature `0`)

**Result:** Out of **31 engines** attempted on the 16GB Mac mini, **only 2 passed** (**Splash 1.8.2** at `53.88 tok/s` and **Sushi** at `50.06 tok/s`). Pushing Splash further cleared **3 fresh 100,000-token documents** at **`43.36 tok/s`** median with **`72/72`** accuracy.

---

## Copy-Paste Splash 1.8.2 Setup (Zero Code Changes)

Use official unmodified **Splash 1.8.2** with Unsloth **`Qwen4-35B-A3B-UD-IQ4_XS`** and **DFlash2** speculative decoding enabled, plus these 6 built-in flags:

```bash
--language-only \
--max-concurrent-requests 1 \
--reasoning-effort none \
--kv-format nvfp4 \
--state-format bf16 \
--ple-memory 64M \
--max-cache-disk 0
```

### Which Profile to Use

| Use Case | Model | Context Cap | Expert Memory Flag | Measured Speed | Why |
|---|---|---:|---|---:|---|
| **Everyday multi-turn chat & coding** | `UD-IQ4_XS` + DFlash2 | `43K–47K` | *(leave on Auto)* | ~`41 tok/s` retrieval · ~`25 tok/s` coding | Keeps RAM prompt cache alive between turns (`1–2s` follow-up vs `39s` on fixed `5800M`). |
| **Massive 100K document lookups** | `UD-IQ4_XS` + DFlash2 | `--max-context 102400` | `--expert-memory 5400M` | **`43.36 tok/s`** (`72/72`) | Frees enough RAM for 100K fresh input tokens (`~80s` first word). |
| **Peak single-shot 40K benchmark** | `UD-IQ4_XS` + DFlash2 | `--max-context 43K` | `--expert-memory 5800M` | **`53.88 tok/s`** (`72/72`) | Keeps 479 extra experts resident in RAM; best for 1-shot lookups, slower in multi-turn chat. |
| **Maximum local coding logic** | `UD-Q4_K_XL` + DFlash2 | `48K` | *(Auto)* | ~`20 tok/s` | Stronger complex business logic (`18/20` booking scenarios vs `15/20` on XS). |

---

## What's Inside This Folder

- **[engines/ALL-31-ENGINES.md](engines/ALL-31-ENGINES.md)** — Full scoreboard of all **31 attempted engines** (plus 9 more reviewed = 40 total), **exact reasons every failed engine didn't load or timed out**, same-file accuracy differences, and a deep dive on the **2 winners (Splash vs Sushi)**.
- **[SPLASH-DEEP-DIVE.md](SPLASH-DEEP-DIVE.md)** — Full tuning progression (`13.76 → 53.88 tok/s`), SSD wear drop (`-98.2%` writes: `1,609 MB → 29 MB`), the `5800M` vs `Auto` chat speed trap, 100K context verification, `XS` vs `XL` vs Cloud `BF16` software builds, and the 12-turn Mosskeep test (`92K` context).
- **[benchmark-40k/](benchmark-40k/)** — Runnable 3×40K replay harness (`replay.py`, `files.json`, `answers.json`, `runs.csv`, `engines.csv`, `excluded.csv`, `modified.csv`, `SHA256SUMS.txt`).
- **[benchmark-100k/](benchmark-100k/)** — 3×100K verification runs (`three-runs.md`, `three-runs.csv`).
- **[mosskeep/](mosskeep/)** — 12-turn local coding log (`results.md`, `results.csv`) and screenshots (`captures/`, including `"Light the Beacons"` at 83K context).

---

## Official Links

- **Qwen4-35B-A3B (Hugging Face):** https://huggingface.co/Qwen/Qwen4-35B-A3B
- **Unsloth GGUF (`UD-IQ4_XS` & `UD-Q4_K_XL`):** https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- **Splash:** https://github.com/incoai/splash
- **Sushi:** https://github.com/beamivalice/sushi
- **llama.cpp:** https://github.com/ggml-org/llama.cpp
- **Strata:** https://github.com/Niko1221/Strata
- **oMLX:** https://github.com/jundot/omlx
