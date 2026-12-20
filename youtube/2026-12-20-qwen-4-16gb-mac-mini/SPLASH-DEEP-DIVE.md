# Splash 1.8.2 Deep Dive: From Failing at 14 tok/s to 100,000 Tokens on a 16GB Mac Mini

All measurements below were captured on a **completely stock 16GB Apple M6 Mac mini** (256GB SSD, macOS 27.0, zero `iogpu.wired_limit_mb` hacks) running the **unmodified official Splash 1.8.2 release** (all 121 installed files verified against upstream).

---

## 1. The Zero-Code Tuning Staircase (`13.76 → 53.88 tok/s`)

With Unsloth **`Qwen4-35B-A3B-UD-IQ4_XS`** (`29.84 GiB` across two files) and **DFlash2** selected, Splash actually **failed** out of the box. Flipping **6 built-in serving flags** delivered a **~4x speedup** and perfect accuracy across all 3 fresh 40K documents:

| Splash 1.8.2 Profile (`IQ4_XS` + DFlash2) | Median Speed | First Visible Text | Full Time | Records /72 | Codes /9 | Golden 4 Passes |
|---|---:|---:|---:|---:|---:|---:|
| Stock defaults | `13.76 tok/s` | `103.22 s` | `141.96 s` | `27/72` *(cut off)* | — | `0/3` |
| Turn hidden thinking off only (`--reasoning-effort none`) | `15.50 tok/s` | `35.68 s` | `87.13 s` | `72/72` | `9/9` | `0/3` |
| Tuned flags + **Automatic** expert memory | `41.44 tok/s` | `32.75 s` | `51.87 s` | `72/72` | `9/9` | `2/3` (`36.39`, `41.44`, `43.64`) |
| Tuned flags + **`--expert-memory 5800M`** | **`53.88 tok/s`** | **`32.46 s`** | **`46.68 s`** | **`72/72`** | **`9/9`** | **`3/3`** |

### What Each of the 6 Built-In Flags Does
```bash
--language-only \
--max-concurrent-requests 1 \
--reasoning-effort none \
--kv-format nvfp4 \
--state-format bf16 \
--ple-memory 64M \
--max-cache-disk 0
```
1. `--reasoning-effort none`: Stops hidden `<think>` tokens from eating the output limit and cutting `103s` wait down to `36s`.
2. `--kv-format nvfp4`: Shrinks the attention KV cache from 8-bit down to NVFP4 so 40K–100K context fits in 16GB RAM alongside experts.
3. `--state-format bf16`: Drops recurrent layer state from FP32 to BF16 to reclaim additional unified memory.
4. `--ple-memory 64M`: Caps the 20.5B per-layer embedding lookup table cache at 64 MB in RAM (streaming lookups cleanly).
5. `--max-cache-disk 0`: Disables disk conversation caching — cutting SSD writes by **98.2%** while keeping fast in-RAM prompt caching active.
6. `--language-only --max-concurrent-requests 1`: Removes unused vision/multi-slot memory overhead on a single-user 16GB machine.

**Why DFlash2 helped so much:** A tiny draft model predicts several upcoming tokens at once and Qwen 4 verifies them in a single pass — hitting **92.5%–95.5% draft acceptance** on structured JSON/extraction tasks.

**Why `5800M` jumped speed another 30%:** At 43K context, `Auto` kept **2,826** of 10,240 experts resident in RAM while `5800M` kept **3,305** resident (+479 experts), cutting whole-device reads per answer from `131.78 GB` down to `112.67 GB`.

---

## 2. SSD Wear Test: `-98.2%` Fewer Bytes Written

Logged directly from macOS drive counters across **4 matched 41,000-token tasks**:

| Setting | Total SSD Reads (4 runs) | Total SSD Writes (4 runs) | Swap-Outs | RAM Prompt Cache Follow-Up Wait |
|---|---:|---:|---:|---:|
| Stock disk cache ON | ~`679 GB` | **`1,609 MB`** | `0` | `33.6 s → 1.13 s` |
| **`--max-cache-disk 0`** | ~`707 GB` | **`29 MB` (`-98.2%`)** | **`0`** | **`33.6 s → 1.13 s`** *(zero SSD writes)* |

Flash storage wears out from **writing and erasing cells**, not reading. Streaming experts is almost pure reads — once disk conversation caching is turned off, writes drop to near zero while in-RAM prompt caching still cuts follow-up waits from ~34s down to ~1s.

---

## 3. The Speed Trap: Why `5800M` Loses to `Auto` in Real Chats

Unified memory on a 16GB Mac is a seesaw between **resident model experts** (raw tok/s) and **RAM conversation cache** (reusing prior turns). Pinning `5800M` to experts left too little room to keep the conversation cached between turns on a **3-turn build / edit / check coding session** (47K cap):

| XS Profile | Turn 1 Build | Turn 2 Edit | Final Turn First Word | Cached Tokens Reused | Whole Session |
|---|---:|---:|---:|---:|---:|
| **`Auto`** | `94.95 s` | `80.81 s` | **`1.93 s`** | `41,024` / `44,128` | **`178.8 s`** |
| `5800M` | `87.00 s` | `102.45 s` | `39.19 s` | **`0`** | `229.9 s` |

`Auto` was also more consistent across **4 repeats of harder unnumbered documents** (`17/72` four times straight vs `9, 9, 9, 16/72` on `5800M`).  
**Takeaway:** Leave expert memory on **`Auto`** for real multi-turn chats; only pin fixed expert RAM for single massive 1-shot lookups.

---

## 4. Pushing Past 40K → 100,000 Fresh Input Tokens (`43.36 tok/s`, `72/72`)

Lowering expert memory slightly to **`--expert-memory 5400M`** freed enough RAM for **`--max-context 102400`**. Across **3 completely fresh 100,000-token documents** (zero cache reuse, 8 records near start + 8 middle + 8 end + 3 codes each):

| File | Speed | First Word | Total Time | Records in Order | Codes | Result |
|---|---:|---:|---:|---:|---:|---|
| File 7 | `42.29 tok/s` | `80.0 s` | `98.2 s` | `24/24` | `3/3` | **Pass** |
| File 8 | `43.40 tok/s` | `80.0 s` | `97.9 s` | `24/24` | `3/3` | **Pass** |
| File 9 | `43.36 tok/s` | `80.0 s` | `97.7 s` | `24/24` | `3/3` | **Pass** |
| **Median / Total** | **`43.36 tok/s`** | **`80.0 s`** | **`97.9 s`** | **`72/72`** | **`9/9`** | **`3/3 Pass`** |

Full logs: [benchmark-100k/three-runs.md](benchmark-100k/three-runs.md) · [benchmark-100k/three-runs.csv](benchmark-100k/three-runs.csv).  
*(Honest upper limits: at 82K on an earlier `5500M` run it hit `46.19 tok/s` and found `70/72` records anywhere [`56/72` ordered]; at 123K it stayed alive without crashing at `~27 tok/s` while accuracy slipped to `16/24`.)*

---

## 5. Intelligence Check (`IQ4_XS` vs `Q4_K_XL` vs Cloud `BF16`) & Mosskeep at `92K`

- **Easy calculator app:** All three tied at **`58/58`** automated checks.
- **Harder 40K rental booking app** (20 multi-step browser scenarios + 2 browser self-check repair rounds; correct first invoice = **`$500`**):
  - Round 1 invoices: Local `IQ4_XS` = `$524` · Local `Q4_K_XL` = **`$500`** · Cloud `BF16` = `$548` (off-by-one weekend surcharge bug).
  - After 2 self-check rounds: **`Q4_K_XL` = `18/20`** (`~20 tok/s`) · **`IQ4_XS` = `15/20`** (up from `0`) · **Cloud `BF16` = `2/20`** at 40K (even though `BF16` scored `19/20` first try without the 40K notes!).
- **Mosskeep Tower Defense (12-Turn Single Chat to `92,017` Tokens):**
  - Built across **12 versions** on `IQ4_XS` (`5400M`, `102K` cap) with **zero manual code edits** — **`12/12`** passed automated browser gameplay & campaign tests.
  - Honest coding speed: **`25.41 tok/s` median** (`23.27 tok/s` on turn 12) because fresh HTML/JS is harder for speculative decoding to guess than structured JSON. Cached turns still started typing in **`3–10 s`** past `66K` tokens.
  - **Turn 12 ("Light the Beacons" at `83,352` input tokens):** Recalled all 3 secret details defined **only in message #1** (absent from versions 2–11): press **`B`** to toggle, **pulsing gold halos** on both towers, and **`"Beacons on"`** in the HUD. Full log & screenshots: [mosskeep/results.md](mosskeep/results.md).
