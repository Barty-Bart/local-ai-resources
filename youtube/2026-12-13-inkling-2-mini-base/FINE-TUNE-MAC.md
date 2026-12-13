# Fine-tuning Inkling 2 Mini Base with a Mac

I trained on an NVIDIA machine, so this page is an overview and not a tested recipe. The steps are the same as in the [RTX guide](FINE-TUNE-RTX.md), but the Mac needs different tools. `train.py` and `ask.py` in this folder are written for NVIDIA cards and won't run on a Mac.

## The easiest way: train in the cloud, use it at home

1. **Get your data ready on the Mac.** Use the format in [`train.jsonl`](fine-tune/train.jsonl). `make_data.py` runs on a Mac, so you can build and change the practice data there.
2. **Train it somewhere else.** There are two choices:
   - [Tinker](https://github.com/thinking-machines-lab/tinker-cookbook) runs the GPUs for you and charges for the text you train on. A run as small as mine works out at a few cents.
   - Rent a cloud GPU with 80 GB of memory and follow the [RTX guide](FINE-TUNE-RTX.md) on it.
3. **Download the adapter.** Mine was 30 MB.
4. **Build it into the model,** which is called merging, and convert the result to a format your Mac app can open. I haven't done this step with Inkling 2 Mini Base. [drost-ai's project](https://github.com/drost-ai/finetune-inkling-2-mini) shows it for the finished chat version.

## Training on the Mac itself

It's possible, but it's early and you'll need to be comfortable with Python.

- **You need a Mac with 64 GB of memory or more.**
- Apple's tool for this is [MLX](https://github.com/ml-explore/mlx-lm). When I checked on 12 December 2026, its support for this model was [still being finished](https://github.com/ml-explore/mlx-lm/pull/2086).
- Mattermost has released [a training kit for Inkling 2 Mini on Mac](https://github.com/mattermost/inkling-mlx-training). They say a 64 GB Mac is enough. It's built for the finished chat version, so check that it works with the Base model before you plan around it.

## Running the raw model on a Mac

You don't need to train anything to try it.

| Version | Size | Runs in |
|---|---|---|
| [GGUF, 4-bit](https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF) | 15 to 17 GB | [llama.cpp](https://github.com/ggml-org/llama.cpp) |
| [GGUF, 8-bit](https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF) | 28 GB | llama.cpp |
| [MLX, 4-bit](https://huggingface.co/pratikgx/Inkling-2-Mini-Base-MLX-4bit) | 17 GB | Apps and tools with early MLX support for this model |

A 64 GB Mac has room for any of these. GGUF and MLX are two file types for running models at home. 4-bit and 8-bit say how far the numbers were squeezed, and 4-bit is smaller.

Turn off the chat template, the hidden formatting that chat apps add around your message, and send plain text. The raw model hasn't learned a chat format, so it carries on from whatever you type.
