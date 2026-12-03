# Test numbers: Strata on a 16 GB Mac mini

My own measurements, 2 Dec 2026. 16 GB Apple Silicon Mac mini, Strata 0.2.23 (engine 0.1.70, Metal), LM Studio 0.4.26 (llama.cpp engine 2.84.0). One app running at a time, same prompts, 8K context, drafting off. Script: [configs/bench.py](configs/bench.py). Speeds are medians of repeated runs.

## Small model: Inkling-2-Mini UD-Q2_K_XL (the same 9.14 GB file in both apps)

| | LM Studio | Strata, normal settings | Strata, graphics limit 14 GB |
|---|---|---|---|
| Writing, short question | 11.8 tok/s | doesn't run (out of graphics memory) | **20.8 tok/s** |
| Writing, short story | 11.7 tok/s | doesn't run | **19.9 tok/s** |
| First word, short question | **0.54–0.58 s** | — | 1.28–1.48 s |
| Reading a 6,315-token document | 187 tok/s, first word at 33.7 s | — | **269 tok/s, first word at 23.4 s** |
| Memory | 8.5 GB loaded | 11.81 GiB needed vs 11.84 GiB allowed → crash | 11.8 GB arena; 2% free, 5.2 GB swap |

LM Studio's speed didn't change with the 14 GB setting.

## Big model: Qwen3.8-Flash-Next Q2_0 (125B, 66.4 GB of files)

LM Studio refused to load it ("requires approximately 65.32 GB of memory", loading it would likely freeze the system).

| Experts kept in memory (arena) | Short question | Short story |
|---|---|---|
| 0.8 GB (Strata's own pick) | 5.0 tok/s | 5.4 tok/s |
| 4 GB | 8.2 tok/s | 9.3 tok/s |
| 6 GB | 9.8 tok/s | 11.5 tok/s |

- Setup from files already on the disk: 46 s.
- First word on a short question at default: 5.2–5.5 s. A 3,559-token document: first word after 34 s.
- At 6 GB, about a quarter of memory was still free. We stopped there.

## The SSD

Read from the Mac's own disk counters before and after each run (default arena):

- Reads: about 699 GB in 236 s, roughly 3 GB/s (the drive running flat out), about 0.7 GB per token.
- Writes: 73–155 MB per 2-minute run, about normal background activity.

SSD wear is counted in writes, not reads. We didn't test years of this, so the long-term effect is still an open question.

## Not tested
- Answer quality. The 125B here is a 2-bit build.
- Hy4-Flash (220B). Its smallest build needs about 138 GB of disk.
- Arena sizes above 6 GB on 16 GB.
