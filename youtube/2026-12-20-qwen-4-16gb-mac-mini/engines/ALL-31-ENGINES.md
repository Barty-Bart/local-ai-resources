# All 31 Engines Tested on a 16GB M6 Mac Mini (Qwen4-35B-A3B)

To make sure every serious local AI engine (including viewer suggestions scraped from 802 comments across 21 videos) got a fair shot, we researched **40 projects** and attempted **31 engines/backends** on a stock **16GB Apple M6 Mac mini** (256GB SSD, macOS 27.0, zero memory limit hacks).

- **Passed the Golden Four (2):** `Splash 1.8.2` (`53.88 tok/s`), `Sushi` (`50.06 tok/s`)
- **Completed 40K but too slow or degraded accuracy (12 + 1 repeat):** `BigMoeOnEdge`, `Strata`, `InferSSD`, `QuestWend`, `llama.cpp`, `LM Studio` (File 1), `oMLX` (both weight sets), `Magnitude`, `Basalt`, `QVex`, `AirMind`, `PolyStrata`
- **Failed to load, crashed, OOM'd, or timed out on 40K (17):** Listed below with the exact measured reason for every single one.

Raw CSV logs: [benchmark-40k/runs.csv](../benchmark-40k/runs.csv) · [benchmark-40k/excluded.csv](../benchmark-40k/excluded.csv) · [youtube-runs.csv](youtube-runs.csv) · [youtube-sources.csv](youtube-sources.csv)

---

## 1. Deep Dive: The 2 Engines That Passed the Golden Four

Both surviving engines scored **`72/72` records in exact order**, **`9/9` reference codes**, and cleared **40 tok/s on all 3 fresh 40K documents** (40,466–40,828 input tokens, zero cache reuse, temperature `0`):

| Engine | Weights | Median Speed | Median First Word | Median Total Time | Rows /72 | Codes /9 | Notes |
|---|---|---:|---:|---:|---:|---:|---|
| **[Splash 1.8.2](https://github.com/incoai/splash)** | Unsloth `UD-IQ4_XS` + DFlash2 | **53.88 tok/s** | **32.5 s** | **46.7 s** | **72/72** | **9/9** | Tuned with 6 built-in flags + `5800M` expert RAM (unmodified release). Also cleared 3×100K at `43.36 tok/s`. |
| **[Sushi](https://github.com/beamivalice/sushi)** | Custom `STQ 4bpw` + MTP | **50.06 tok/s** | **54.5 s** | **~70 s** | **72/72** | **9/9** | Very strong out-of-the-box speed using its own `STQ` format; failed a separate 48K file at `16/24` and slipped to `16/24` at 123K (`36.64 tok/s`). |

### Why Splash Felt Almost Twice as Fast as Sushi
On a bar chart, `53.88` vs `50.06 tok/s` looks close. In actual use, **time to first word** separated them completely:
- **Splash** started typing in **`32.5 s`** and finished the **entire reply in `46.7 s`**.
- **Sushi** didn't print its **first word until `54.5 s`** and finished around **`70 s`**.
- On all 3 documents, Splash finished its full answer before Sushi printed a single character.

*(Fairness note: Splash received the deepest flag tuning search across expert memory, KV cache, recurrent state, and draft settings. See [SPLASH-DEEP-DIVE.md](../SPLASH-DEEP-DIVE.md) for the full Splash breakdown.)*

---

## 2. Engines That Completed 40K (Too Slow or Degraded Accuracy)

### Accurate (`72/72` on 3 files, or `24/24` on File 1) — Too Slow for Golden Four

| Engine | Weights | Median Speed | Accuracy | Notes |
|---|---|---:|---|---|
| [BigMoeOnEdge](https://github.com/Helldez/BigMoeOnEdge) | `IQ4_XS` | `18.87 tok/s` | `72/72` · `9/9` | Fastest non-passing accurate engine, but very slow prefill on earlier checks (`610 s`). |
| [Strata](https://github.com/Niko1221/Strata) | `IQ4_XS` | `13.10 tok/s` | `72/72` · `9/9` | Rock-solid accuracy, just ~4x slower than tuned Splash. |
| [InferSSD](https://github.com/wici-ai/inferssd) | `IQ4_XS` | `12.72 tok/s` | `72/72` · `9/9` | Clean streaming retrieval (`98.4 s` first word on file 8). |
| [QuestWend](https://github.com/kishida/questwend) | `IQ4_XS` | `9.75 tok/s` | `72/72` · `9/9` | Accurate, ~`292 s` first word on 40.8K fresh tokens. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `IQ4_XS` | `7.14 tok/s` | `72/72` · `9/9` | Reference baseline; accurate even across CPU-expert, MTP, and DFlash trials. |
| **oMLX (viewer `oQ4e-mtp`)** | `oQ4e-mtp` | `8.61 tok/s` | `24/24` · `3/3` *(File 1)* | Needed `16` resident experts + `xgrammar`; MTP accepted `527/528` drafts; `1m 44s` first word. |
| **LM Studio** *(bundled Metal llama.cpp)* | `IQ4_XS` | `8.20 tok/s` | `24/24` · `3/3` *(File 1)* | Exact byte-identical answer to Splash, but took **22 min 9 sec** (`1,329 s`) to print the first word. |

### Degraded Accuracy on Identical 40K Documents

| Engine | Weights | Median Speed | Rows /72 | Codes /9 | What Happened |
|---|---|---:|---:|---:|---|
| [Magnitude](https://github.com/magnitudedev/magnitude) | `IQ4_XS` | `19.02 tok/s` | `69/72` | `9/9` | Missed 3 records on File 9 (`21/24`) using the exact same `IQ4_XS` file as Splash & llama.cpp (`24/24`). |
| [AirMind](https://github.com/fxsjy/AirMind) | `IQ4_XS` | `19.39 tok/s` | `56/72` | `6/9` | Duplicated 1 entry on File 9, shifting the final 8 positions out of order (`16/24`). |
| [PolyStrata](https://github.com/simplexai-labs/PolyStrata) | `IQ4_XS` | `24.00 tok/s` | **`0/72`** | **`0/9`** | Looked faster than Strata/BigMoeOnEdge, but returned broken JSON / unusable output on all 3 files. |
| [Basalt](https://github.com/goodmai/basalt) | MLX mixed 4/5 | `4.73 tok/s` | `63/72` | `9/9` | Byte-identical output to QVex, oMLX, and patched NVSpool on File 9 (all skipped record 16 → `15/24`). |
| [QVex](https://github.com/Ry682/QVex) | `Q4_K_XL` | `7.22 tok/s` | `60/72` | `9/9` | Same skipped record on File 9 (`15/24`). |
| [oMLX](https://github.com/jundot/omlx) *(original mixed 4/5)* | MLX mixed 4/5 | `9.44 tok/s` | `55/72` | `9/9` | Same skipped record on File 9 (`15/24`). |
| *NVSpool (locally patched copy)* | MLX mixed 4/5 | `6.35 tok/s` | `63/72` | `9/9` | Stock NVSpool failed (see below); local patch reading mixed 4/5-bit widths matched Basalt/QVex/oMLX byte-for-byte. |

---

## 3. All 17 Engines That Failed, Crashed, or Timed Out — Exact Reasons

Every single failed engine was verified directly on the 16GB M6 Mac mini (including follow-up live verification checks on `Mote`, `Qwegn`, and `qwen4-metal` on 20 Dec 2026).

### A. Hard 16GB RAM / GPU Memory / Swap Walls (7 Engines)

| Engine | Weights Tested | Exact Reason It Failed |
|---|---|---|
| **[Mote](https://github.com/ddalcu/mote)** (`v0.1.1`) | `IQ4_XS` | `mote models` reports the 16GB Mac's GPU can hold `9 GB` and marks **every single Qwen 4 pack** (even 1-bit `UD-IQ1_S`, and `UD-IQ4_XS` at `19 GB` GPU) as **`does not fit`**. Forcing `IQ4_XS` on 17 Dec **hard-rebooted the Mac mini** within 2 minutes of loading. |
| **[Qwegn](https://github.com/qwegnai/qwegn)** (`qwg`) | `QWP_4` | All 8 launch attempts exited before answering (including MTP, plain, DFlash, and 4K). `qwg plan` returns an instant **`REFUSE`**: requires **`34.38 GB`** (`33.92 GB` resident weights + KV/GDN) vs `17.18 GB` total RAM — **short by `17.20 GB`**. |
| **[qwen4-metal](https://github.com/calgulbenkian/qwen4-metal)** | `IQ4_XS` | Refused to load at a 14 GiB GPU cap (estimated `18.9–20.8 GB` GPU-resident). Live uncapped retry on a tiny 4K 1-word prompt tried to allocate `20.8 GB` and spiked macOS swap to **`3.75 GB` in 6.4 seconds** before printing a single word. |
| **Ollama** (`0.40.23`) | `IQ4_XS` | Imported both GGUF shards cleanly (with pruning disabled), then spiked to **`5,942 MiB` (~5.9 GB) swap** during model load and tripped the memory guard. |
| **[ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp)** | `IQ4_XS` | Metal build with CPU experts spiked to **`5,072 MiB` (~5.1 GB) swap** during load and tripped the memory guard. |
| **mlx-serve** (`26.12.4`) | `oQ4e-mtp` | Even with `--no-ple-gpu`, preflight estimated **`24.7 GB` required vs `11.8 GB` available** and refused to start. |
| **[MetalMoE](https://github.com/axiom4/metalmoe)** | `Q4_K_XL` | Started on XL, disabled its 4 GB expert cache due to mismatched matrix sizes, then failed with a weight outside GPU chunks. |

### B. Hard Loader / Qwen 4 Architecture Rejections (7 Engines)

| Engine | Weights Tested | Exact Reason It Failed |
|---|---|---|
| **[MLXcel](https://github.com/lablup/mlxcel)** (`v0.9.0`) | `oQ4e-mtp` | Loader rejected `model_type: qwen4_moe` (sizing estimator also projected `38.59 GB` total at 44K). |
| **Jan** (`0.8.8` Swift MLX backend) | `oQ4e-mtp` | Bundled Swift MLX loader rejected `model_type: qwen4_moe`. |
| **MLX-LM** (`0.32.3.dev8`) | `oQ4e-mtp` | Standalone MLX-LM loader rejected `model_type: qwen4_moe`. |
| **[vLLM Metal](https://github.com/vllm-project/vllm-metal)** (`0.35.0`) | `oQ4e-mtp` | Metal plugin detected, but Transformers `5.25.1` rejected `model_type: qwen4_moe` while reading config. |
| **[MTPLX](https://github.com/youssofal/MTPLX)** (`3.1.0`) | `oQ4e-mtp` | Detected 76 MTP tensors, then refused the custom tokenizer code required by the Qwen 4 checkpoint. |
| **SGLang** (`1.0.0` MPS) | `oQ4e-mtp` | Default cache required unsupported state snapshots on macOS; fallback required page size `1` while Qwen 4 forced `64`. |
| **[NVSpool](https://github.com/jhdcho/nvspool)** *(stock)* | MLX mixed 4/5 | Stock build misread 5-bit expert down-projections as 4-bit and failed before producing any text *(a local patched copy later ran at `6.35 tok/s`, `63/72`)*. |

### C. Timeouts / Too Slow for 40K Context (3 Engines)

| Engine | Weights Tested | Exact Reason It Failed |
|---|---|---|
| **[colibrì](https://github.com/JustVugg/colibri)** | `IQ4_XS` | Answered short prompts, then hit the **40-minute timeout** on the 40K document. |
| **Lemonade** (`2026.51.5`) | `IQ4_XS` | Loaded `IQ4_XS` and answered a short control prompt (`33.7 s`), then hit its **600-second (10-min) proxy timeout** after reading only `16,397 / 40,586` prompt tokens (~25 min estimated prefill alone). |
| **[RustingStrata](https://github.com/RustingStudio/RustingStrata)** (`1.8.6` CPU) | `IQ4_XS` | Apple Silicon Metal still on roadmap; CPU build prefilled at ~`5 tok/s` and tripped the disk headroom guard at `6.9 GiB` free after `3,456` tokens. |

---

## 4. Other 9 Projects Reviewed (Not Launched on the 16GB Mini)

Checked via sizing tools, build checks, or official docs before launch:
- **Insufficient RAM / 32GB+ target:** `Inferd` (`13.6 GiB` served weights vs `11.8 GiB` Metal cap), `DankAttn` (32GB+ W4), `tokspur` (32GB+).
- **Lower-precision / different target only:** `LiteRT-LM` (`Q2` 2.4-bit ran separately at `45.96 tok/s`, `16/24` rows), `qwen4_fast` (`IQ3_XXS` 16K on 16GB), `WarpGrid` (Q2/Q3), `Slipstream` / `flash-moe` (different Qwen family), `Kapitsa` (no verified 16GB 4-bit streaming path), `Rapid-MLX` (disk KV cache only).
- **Build / disk / platform stops:** `TurboSpark` (importer rejected XL GGUF), `MoEShift` / `Lowen` / `qwen4-metal-runner` (separate repacked weights exceeded remaining disk or required missing toolchain), `AirLLM` (rejected Qwen4 arch), `UnbiasedStrata` (Linux/NVIDIA compiler required), `Radiance` (failed to compile/link on Apple Silicon), `QwenSpark` / `qwen4-mac` / `Linger` (shared backends already tested above).
