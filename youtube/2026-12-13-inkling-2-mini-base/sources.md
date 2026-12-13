# Sources and corrections

I ran the three training runs myself, and [the results page](tests.md) has the numbers. Everything else in the video comes from the links below. I checked them on 12 and 13 December 2026.

## Corrections and clarifications

- **06:40, QLoRA on home cards.** What I say is true for many models, but the usual setup doesn't help much with this one. I loaded it in 4-bit with bitsandbytes, the usual tool, and it still took 48 GB. Most of this model sits in parts that bitsandbytes doesn't shrink. So it **won't fit** on a 24 GB or 32 GB card that way. Use the cloud, as shown at 20:08.
- **17:14, Intel and AMD PCs.** I say the same script works right out of the box. It uses standard tools that support those PCs, but I've only run it on my own ARM laptop.
- **17:54, loading in 70 to 160 seconds.** That was on the day. When I ran the cleaned-up scripts again later, it took about 24 seconds.
- **22:03, the 80 GB cloud card.** My runs peaked at 51 GB, so there should be plenty of room. I haven't run the script on a rented card, and the 20 minutes is my laptop's time.
- **18:37, "four examples at a time".** It reads them one by one, then makes one change after every four.
- **06:30, "often around 100 megabytes".** Mine came out at 30 MB. The size depends on the settings.
- **23:02, merging on the CPU in five seconds.** That's drost-ai's result with the finished chat version. I haven't merged my own adapter.

## My own numbers

| In the video | Where it comes from |
|---|---|
| Times, memory, scores and answers for the three runs | [Results](tests.md) and the [files for each run](fine-tune/results/) |
| About 46 tokens per second on my Mac Studio (00:20) | [My engine tests](../2026-12-12-local-ai-engines-explained/tests.md#writing-speed), using the finished chat version |

Claude marked the test answers against the shop's rules. You can read all of them and mark them yourself.

## The model

| Claim | Source |
|---|---|
| Released on 11 December 2026, before any chat training, under Apache 2.0 | [Launch post](https://thinkingmachines.ai/news/inkling-2-mini-base/) |
| 26.4 billion parameters, middle layers run three times, text and images, up to 512K tokens of context | [Model card](https://thinkingmachines.ai/model-card/inkling-2-mini-base/) |
| Pruned, then repaired using a larger model. Training text was cleaned and filtered. | [Model card](https://thinkingmachines.ai/model-card/inkling-2-mini-base/) |
| The "capital of France" examples | [Launch post](https://thinkingmachines.ai/news/inkling-2-mini-base/) |
| 79.2% on SWE-bench Verified and 77.9% on SWE-bench Pro v2 Hard. These are Thinking Machines' own results for the **finished chat version**, not for Base. | [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| One file of 19.5 GB, and 32 GB or more of GPU memory recommended to run it | [Hugging Face page](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base) |
| Smaller versions: 15.1 to 17.5 GB in 4-bit, 27.8 GB in 8-bit | [GGUF files](https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF) and [MLX 4-bit](https://huggingface.co/pratikgx/Inkling-2-Mini-Base-MLX-4bit) |

## How training works

| Claim | Source |
|---|---|
| Learning from example answers, then from ratings (SFT and RLHF) | [InstructGPT paper](https://arxiv.org/abs/2203.02155) |
| LoRA: lock the model and train a small add-on | [LoRA paper](https://arxiv.org/abs/2106.09685) |
| QLoRA: the same, with the model squeezed to 4-bit | [QLoRA paper](https://arxiv.org/abs/2305.14314) |
| DPO: learn from a better and a worse answer | [DPO paper](https://arxiv.org/abs/2305.18290) |
| Teaching reasoning with problems that can be checked | [DeepSeek-R1 paper](https://arxiv.org/abs/2501.12948) |
| 1,000 careful examples beat 52,000 messy ones | [LIMA paper](https://arxiv.org/abs/2305.11206) |
| Looking facts up works better than training them in | [Fine-tuning or retrieval?](https://arxiv.org/abs/2312.05934) |

## Datasets and cloud training

| Claim | Source |
|---|---|
| UltraChat 200k, MIT licence, about 208,000 conversations | [Hugging Face](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k) |
| Hermes Function Calling, Apache 2.0 | [Hugging Face](https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1) |
| OpenThoughts, Apache 2.0, about 114,000 examples | [Hugging Face](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k) |
| Tinker prices for Base: $0.15, $0.50 and $0.75 per million tokens for reading, writing and training | [Tinker prices](https://tinker-docs.thinkingmachines.ai/tinker/models/models_and_pricing/) |
| A 46.9 million token training run for $35.17 | [drost-ai on GitHub](https://github.com/drost-ai/finetune-inkling-2-mini) |

The mix of 60% open data and 40% your own is my rule of thumb. It isn't from a study.

[Video page](README.md) · [Results](tests.md) · [Report a correction](https://github.com/Barty-Bart/local-ai-resources/issues)
