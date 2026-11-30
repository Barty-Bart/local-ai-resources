# Numbers measured in the video

Machine: Mac Studio M3 Ultra, 512 GB (the model ran there and was used from a MacBook over LM Link). LM Studio 0.4.29. Model: Gemma 4 12B, Q8_0 build (12.84 GB file).

| What | Setting | Memory LM Studio estimated |
|---|---|---|
| Load the model, default context | ~8K tokens | 14.19 GB |
| Max context the model allows | 262K tokens | ~53 GB |
| Target 16 GB | ~20,700 tokens | 16 GB |
| KV cache K = Q8 | ~20K tokens | 15 GB (from 16.1) |
| KV cache K = Q8, V = Q4 | ~20K tokens | 13.8 GB |
| KV cache on, back to 16 GB | ~73,000 tokens | 16 GB |

First chat ("hi there, how are you?"): **36.39 tokens per second** (generation speed shown under the reply).

Rule of thumb from the video: leave 20–50% on top of the model file for the conversation. Context memory grows with context length (on Qwen 3.5 9B, 131K tokens added 5.3 GB to a 6.55 GB model).
