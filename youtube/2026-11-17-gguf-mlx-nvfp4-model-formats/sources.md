# Sources and corrections: GGUF vs MLX vs NVFP4: Which AI Model Should You Download?

Every claim in the video, with where it comes from. Checked 16 November 2026.

The example model I use for sizes is Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B

## Corrections

**02:03, "full precision, which is usually something called FP16"**
Close, but most current releases use BF16, a different 16-bit format. It is still 16 bits per number, so the sizes I give are unaffected. Qwen3.8-27B ships in BF16.
Source: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json

**02:32, "about 75% smaller... something like 15 gigs"**
A bit too optimistic. Real 4-bit files keep scales and some layers at higher precision, so they land at about 4.9 to 5 bits per number. For Qwen3.8-27B, a Q4_K_M file is about 16.5 to 17.5 GB, which is roughly 70% smaller, not 75%. Files near 15 GB exist (IQ4_XS, Q4_K_S), but they are a smaller recipe.
Sources:
- https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md

**03:03, "Q4 is... about a quarter of the size"**
Closer to a third. Q4_K_M is about 31% of the full 16-bit size (17.4 GB vs 55.6 GB). The quality drop is small, as I said: it picks the same top word as the full model about 95% of the time.
Source: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF

**04:18, "The K means that it uses this smarter method"**
A simplification. "K" is the name of a block format (k-quants) where weights are stored in blocks with their own scales. The M and L mixes give some sensitive parts of the model more bits. Choosing which numbers matter most from real data is a separate step (an importance matrix), which both K and IQ files can use.
Sources:
- https://github.com/ggml-org/llama.cpp/pull/1684
- https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md

**07:32, NVFP4 "makes it noticeably faster on those devices"**
Mostly true for reading your prompt (prefill). In llama.cpp the native NVFP4 path on Blackwell cards speeds up prompt processing (about 1.5x on a 27B model in their test), while writing speed stays about the same.
Source: https://github.com/ggml-org/llama.cpp/pull/22196

**07:39, NVFP4 is "about the same size as a Q4"**
True for NVFP4 GGUF files (about 17.1 GB for Qwen3.8-27B). The NVFP4 safetensors versions made for vLLM and SGLang keep some layers at higher precision and are bigger, about 22 to 23 GB.
Sources:
- https://huggingface.co/cdiamond/Qwen3.8-27B-iMatrix-NVFP4-MTP-GGUF
- https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4

**07:49, "on a Mac it doesn't really run in llama.cpp at all"**
Not quite. It does load and run, but only on the CPU. llama.cpp's Apple GPU (Metal) backend does not support NVFP4, so it is very slow. The advice stands: on a Mac, skip NVFP4.
Sources:
- https://github.com/ggml-org/llama.cpp/pull/19769
- https://github.com/ggml-org/llama.cpp/blob/master/ggml/src/ggml-metal/ggml-metal-device.m

**08:35, EXL2 and EXL3 are "very fast if you have one NVIDIA card"**
Too narrow. ExLlamaV3 (EXL3) also splits models across several GPUs. ExLlamaV2 (EXL2) is now archived. Better: very fast on NVIDIA cards when the model fits in their memory.
Sources:
- https://github.com/turboderp-org/exllamav3
- https://github.com/turboderp-org/exllamav2

**09:43, Ollama "does have MLX support on Macs in preview mode"**
Out of date. MLX was in preview from March 2026, but since September 2026 Ollama runs supported models on MLX by default on Apple Silicon. On Windows and Linux it runs GGUF.
Sources:
- https://github.com/ollama/ollama/releases/tag/v0.40.0
- https://ollama.com/blog/mlx

**09:58, llama-server is "the raw engine that LM Studio and Ollama are built on"**
True for GGUF files. llama-server is the server that comes with llama.cpp, and llama.cpp is what LM Studio and Ollama use for GGUF. On a Mac, both also have their own MLX engine.
Sources:
- https://lmstudio.ai/docs/app
- https://github.com/ollama/ollama/releases/tag/v0.40.2

## Sources

### Where models come from
- Model makers like Qwen, Google and DeepSeek upload their open models to Hugging Face, and the community makes smaller versions from them.
  - https://huggingface.co/Qwen/Qwen3.8-27B
  - https://huggingface.co/google
  - https://huggingface.co/deepseek-ai
- Qwen3.8-27B is a 27.8 billion parameter model. At 16 bits it is about 55 GB, which matches the "about 54 gigabytes" I say.
  - https://huggingface.co/api/models/Qwen/Qwen3.8-27B

### Size (the Q number)
- Q8 is about half the full size with almost no quality loss. For Qwen3.8-27B, Q8_0 is 29.1 GB and picks the same top word as the full model 98.7% of the time.
  - https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Q3 and Q2 lose noticeably more. Q3_K_M matches the full model's top word 89.8% of the time and Q2_K 83.5%, against 95% for Q4_K_M.
  - https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Leave memory free beyond the file size. The uploader guidance is to pick a file 1 to 2 GB smaller than your graphics memory. My "about 12 GB usable on a 16 GB Mac" is my own rule of thumb: macOS limits how much memory the GPU can use by default, but Apple does not publish an exact figure.
  - https://huggingface.co/bartowski/Qwen3.8-27B-GGUF

### The recipe (letters after the Q)
- S, M, L and XL are sizes within one level. For example Q4_K_S 16.4 GB, Q4_K_M 17.4 GB, Q4_K_L 18.8 GB. L and XL are variants made by uploaders like bartowski and Unsloth, not the stock llama.cpp tool.
  - https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
  - https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- IQ files hold up better at very small sizes, mainly on NVIDIA and AMD graphics cards. On a CPU they are slower than K files.
  - https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- On the MLX side you will also see names like oQ4.
  - https://huggingface.co/mlx-community/Qwen3.8-27B-oQ4
- Unsloth's "UD" files use Unsloth Dynamic, their own recipe that sets the shrink level layer by layer.
  - https://unsloth.ai/docs/basics/unsloth-dynamic-2.0-ggufs
  - https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- bartowski and mlx-community are common uploaders. For MLX, lmstudio-community is also very popular.
  - https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
  - https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
  - https://huggingface.co/lmstudio-community/Qwen3.8-27B-MLX-4bit

### Formats
- GGUF was made for llama.cpp. It runs on Windows, Mac and Linux, on NVIDIA and AMD cards, and on the CPU alone.
  - https://huggingface.co/docs/hub/gguf
  - https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
  - https://github.com/ggml-org/llama.cpp
- GGUF can split a model between your graphics card and normal memory, so a model that is too big for the card still runs, just slower.
  - https://github.com/ggml-org/llama.cpp
- GGUF and MLX are different formats. Apps that run both, like LM Studio, ship two separate engines.
  - https://lmstudio.ai/docs/app
- MLX is Apple's machine learning framework for Apple Silicon (M1 and newer).
  - https://github.com/ml-explore/mlx
  - https://github.com/jundot/omlx
- On a Mac, MLX is often faster than GGUF. Ollama's own test showed about 112 vs 58 tokens per second when writing (a vendor benchmark).
  - https://ollama.com/blog/mlx
- MLX files are labelled 4bit, 8bit and so on.
  - https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
  - https://huggingface.co/mlx-community/Qwen3.8-27B-8bit
- NVFP4 is NVIDIA's 4-bit format, introduced with its Blackwell chips.
  - https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/
- RTX 50 series cards, DGX Spark and the new RTX Spark machines all have Blackwell chips with native FP4 support.
  - https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/
  - https://www.nvidia.com/en-us/products/workstations/dgx-spark/
  - https://www.nvidia.com/en-us/geforce/news/gfecnt/20266/computex-2026-nvidia-geforce-rtx-announcements/
- NVFP4 can live inside a GGUF file.
  - https://github.com/ggml-org/llama.cpp/pull/19769
  - https://huggingface.co/cdiamond/Qwen3.8-27B-iMatrix-NVFP4-MTP-GGUF
- Older NVIDIA cards can run NVFP4 GGUFs, but without the native speed boost, which only runs on Blackwell.
  - https://github.com/ggml-org/llama.cpp/pull/21896
  - https://github.com/ggml-org/llama.cpp/pull/20644

### Other names on Hugging Face
- Safetensors is the file type of the official full-precision upload. Note that safetensors is just a container: some shrunk versions (FP8, NVFP4, AWQ, GPTQ, MLX) also use it. The official repo with no suffix is the full-size one.
  - https://huggingface.co/docs/safetensors/index
  - https://huggingface.co/Qwen/Qwen3.8-27B
- GPTQ and AWQ are shrunk versions for GPU servers running vLLM.
  - https://github.com/vllm-project/vllm
  - https://huggingface.co/cyankiwi/Qwen3.8-27B-AWQ-INT4
- FP8 is an 8-bit version used mostly on servers.
  - https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- ONNX is an open model format, and OpenVINO runs models on Intel CPUs, GPUs and NPUs.
  - https://onnx.ai/
  - https://github.com/openvinotoolkit/openvino

### Apps
- LM Studio runs GGUF and MLX models, shows whether a file fits your machine, and can serve models locally.
  - https://lmstudio.ai/docs/app
  - https://lmstudio.ai/docs-md/bionic/models/download-local-models
- oMLX is a menu-bar server for running MLX models on Apple Silicon.
  - https://github.com/jundot/omlx
- llama.cpp, LM Studio, Ollama and oMLX can all act as an OpenAI-compatible local server.
  - https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
  - https://docs.ollama.com/api/openai-compatibility
  - https://lmstudio.ai/docs/app
  - https://github.com/jundot/omlx
