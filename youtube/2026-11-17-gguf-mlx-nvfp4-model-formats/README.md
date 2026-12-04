# GGUF vs MLX vs NVFP4: Which AI Model Should You Download?

[![GGUF vs MLX vs NVFP4: Which AI Model Should You Download?](thumbnail.jpg)](https://www.youtube.com/watch?v=8VEFXOXcTgM)

▶️ **[Watch the video](https://www.youtube.com/watch?v=8VEFXOXcTgM)** (published 2026-11-17)

## What's in here

👉 **[Read the transcript](transcript.txt)**: everything I say in the video ([.srt subtitles](transcript.srt))

👉 **[Sources and corrections](sources.md)**: where every claim comes from, and anything I got wrong

## Links from the video

You open a local AI model on Hugging Face and there isn’t one file. There are dozens: GGUF, MLX, NVFP4, Q4_K_M, Q8, Q2_K_XL, IQ3_XXS. Pick the wrong one and it either won’t load, runs slowly, or gives you worse answers than it should.

In this video I break every file name into three pieces: the size (the Q number), the recipe (the letters after it) and the format (which engine can open it). Then I go through the apps that run them, what to pick for a Mac, a Windows PC with an NVIDIA card, an RTX 50 or DGX Spark, and an Intel or AMD laptop, and the mistakes I see people make, including one I made myself with DeepSeek V4 Flash.

The short version: start with Q4_K_M (or the L version if you have room), pick the format that matches your machine, and leave a few gigs free for the conversation.

Sources  
Qwen3.8-27B (example model): https://huggingface.co/Qwen/Qwen3.8-27B  
Unsloth GGUF builds: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF  
bartowski GGUF builds: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF  
mlx-community builds: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit  
llama.cpp: https://github.com/ggml-org/llama.cpp  
GGUF format: https://huggingface.co/docs/hub/gguf  
MLX (Apple): https://github.com/ml-explore/mlx  
oMLX: https://github.com/jundot/omlx  
NVFP4 (NVIDIA): https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/  
NVFP4 on Mac runs on the CPU only (llama.cpp PR): ggml-org/llama.cpp#19769  
Ollama v0.40.0 (MLX by default on Macs): https://github.com/ollama/ollama/releases/tag/v0.40.0

#localai #gguf #mlx

Chapters  
0:00 So many files for one model  
0:58 Why one model comes in so many versions  
1:51 Piece 1: the size (Q4, Q8 and the Q numbers)  
3:45 Piece 2: the recipe (K_M, K_L, IQ, Unsloth UD)  
6:04 Piece 3: the format (GGUF, MLX, NVFP4)  
8:02 Other names you’ll see (Safetensors, GPTQ, AWQ, FP8, EXL, ONNX)  
8:56 The apps that run them (LM Studio, Ollama, oMLX, llama-server)  
10:41 What to pick for your machine  
11:24 Mistakes to avoid
