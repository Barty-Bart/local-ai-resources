# llama.cpp vs Strata vs MLX: Pick the Right Local AI Engine

[![llama.cpp vs Strata vs MLX: Pick the Right Local AI Engine](thumbnail.jpg)](https://www.youtube.com/watch?v=l_64sR23yPM)

▶️ **[Watch the video](https://www.youtube.com/watch?v=l_64sR23yPM)** · 12 December 2026

## Start here

👉 **[Which engine should I try?](SETUP.md)** Pick a starting point for Windows, Linux or Apple silicon, then compare it on your own prompts.

👉 **[My Mac Studio and RTX Spark results](tests.md)** See the exact timings, model formats and what happened when I switched drafting on.

👉 **[Sources and corrections](sources.md)** Find the original benchmarks and the clarification about Strata's defaults.

👉 **[Read the transcript](transcript.txt)** or [get the timed subtitles](transcript.srt).

## About this video

What changes when you swap the engine behind a local AI model? I tested how long my Mac Studio took to start answering a long document, then measured writing speed with a separate short story. I also ran the same prompt on an RTX Spark with three different engine setups.

We’ll look inside the PC, follow a model through memory, and see what happens when three coding agents ask for help at once. The Windows, Linux and Mac guides near the end are designed to pause on.

The RTX Spark runs used different model formats. I tested a GGUF with llama.cpp, a converted model with Strata in WSL, and an NVFP4 pack with Basalt.

## Chapters

| Jump to | Topic |
| --- | --- |
| [00:00](https://youtu.be/l_64sR23yPM?t=0) | Changing engines |
| [00:42](https://youtu.be/l_64sR23yPM?t=42) | Six engines on the desk |
| [01:55](https://youtu.be/l_64sR23yPM?t=115) | llama.cpp and GGUF |
| [03:11](https://youtu.be/l_64sR23yPM?t=191) | Strata and memory limits |
| [05:28](https://youtu.be/l_64sR23yPM?t=328) | Basalt and Blackwell |
| [07:28](https://youtu.be/l_64sR23yPM?t=448) | MLX on Apple silicon |
| [08:49](https://youtu.be/l_64sR23yPM?t=529) | Splash and speculative decoding |
| [11:40](https://youtu.be/l_64sR23yPM?t=700) | oMLX and the prefix cache |
| [12:44](https://youtu.be/l_64sR23yPM?t=764) | Choosing an engine |

## Projects and benchmark sources

- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Strata](https://github.com/Niko1221/Strata)
- [Basalt for Blackwell](https://github.com/jesdga95/basalt)
- [MLX](https://github.com/ml-explore/mlx)
- [MLX LM](https://github.com/ml-explore/mlx-lm)
- [Splash](https://github.com/incoai/splash)
- [oMLX](https://github.com/jundot/omlx)
- [vLLM](https://github.com/vllm-project/vllm)
- [SGLang](https://github.com/sgl-project/sglang)
- [Ollama’s Apple silicon tests](https://ollama.com/blog/mlx)
- [oMLX cache and throughput tests](https://github.com/jundot/omlx/releases/tag/v0.8.2)
