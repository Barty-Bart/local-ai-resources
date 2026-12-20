# Splash XS at 100,000 tokens

**3 of 3 files passed both checks.** The median speed was 43.36 generated tokens/s. The slowest run reached 42.29 tokens/s. The model returned 72/72 records in order and 9/9 reference codes.

A file passes with at least 40 generated tokens/s and a complete, correct response to 100,000 fresh input tokens. Each document asks for eight records from each of three sections and three signed reference codes.

| File | Tokens/s | First text | Total | Rows in order | Codes | Result |
|---|---:|---:|---:|---:|---:|---|
| 7 | 42.29 | 80.0 s | 98.2 s | 24/24 | 3/3 | Pass |
| 8 | 43.40 | 80.0 s | 97.9 s | 24/24 | 3/3 | Pass |
| 9 | 43.36 | 80.0 s | 97.7 s | 24/24 | 3/3 | Pass |

Two new independent runs on files 7 and 9 and the saved file 8 result. Each received exactly one prompt. All three used the same arguments apart from their private service port. The requests used different cache salts. No input tokens were reused.

Qwen4-35B-A3B IQ4_XS on a 16 GB M6 Mac mini. Splash 1.8.2, DFlash2, 5,400 MiB expert memory, 64 MiB lookup-table cache, NVFP4 attention cache, BF16 recurrent state, 102,400-token capacity, temperature zero and a 1,408-token output allowance. Thinking and disk prompt caching were off.

Speed measures generation after the first visible text. The timing check in the CSV uses output tokens after the first divided by the remaining seconds. These three numbered retrieval tasks measure accuracy on the selected documents.

[Results and hashes](three-runs.csv) · [Splash Deep Dive](../SPLASH-DEEP-DIVE.md) · [Back to main folder](../README.md)
