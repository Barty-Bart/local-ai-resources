# Sources and corrections

I ran the [Mac Studio and RTX Spark tests](tests.md) myself. The desktop RTX 5090, Ollama, Splash and oMLX results below come from the teams behind those projects.

## Corrections and clarifications

- [04:14 · Strata defaults](https://youtu.be/l_64sR23yPM?t=254) — I called route-tail skipping an aggressive default. The [Strata project](https://github.com/Niko1221/Strata) explains in `docs/DETAILS.md` that it's been **off by default since 0.2.17**. An explicit setting can still enable it on supported backends. My Mac Studio test used 0.2.20. I wouldn't attribute that speedup to skipping experts.
- [05:57 · Spark comparison](https://youtu.be/l_64sR23yPM?t=357) — Same model family and prompt, three different setups. Basalt used NVFP4, llama.cpp used a Q4 GGUF and Strata used a conversion of the GGUF. The 7,538 tok/s figure measures reading the prompt. See [the separate writing results](tests.md#writing-with-basalt-073).
- [09:28 · NVIDIA and AMD](https://youtu.be/l_64sR23yPM?t=568) — I grouped several PC options together when talking about multi-token prediction. Support depends on the model, build and GPU. **[This Basalt project](https://github.com/jesdga95/basalt) requires supported NVIDIA Blackwell hardware.** It won't run on AMD or the RTX 3060 shown in the illustration.
- [09:38 · What “lossless” means](https://youtu.be/l_64sR23yPM?t=578) — In speculative decoding the target model verifies the draft. With a lossless implementation you keep the target's sampling distribution. Two randomly sampled answers can still differ, and sometimes the extra work makes generation slower.

## Project links

| Project | Where to look |
| --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | GGUF, CPU and GPU support, Metal, CUDA, AMD backends and splitting work between CPU and GPU. |
| [Strata](https://github.com/Niko1221/Strata) | Supported models and streaming experts from storage. My earlier [16 GB Mac mini test](../2026-12-03-strata-16gb-mac-mini/) shows what happens when the model is much larger than memory. |
| [Basalt](https://github.com/jesdga95/basalt) | The Blackwell engine by jesdga95. Check the platform list and supported packs before downloading anything. |
| [MLX](https://github.com/ml-explore/mlx) and [MLX LM](https://github.com/ml-explore/mlx-lm) | Apple's array framework and the language-model package that uses it. |
| [Splash](https://github.com/incoai/splash) | Desktop requirements, supported models and DFlash 2 drafting on Apple silicon. |
| [oMLX](https://github.com/jundot/omlx) | Continuous batching, caching repeated prefixes and using Splash as an external engine. |
| [vLLM](https://github.com/vllm-project/vllm) and [SGLang](https://github.com/sgl-project/sglang) | Serving multiple requests on compatible systems. |

## Results from other teams

| Source | What was measured |
| --- | --- |
| [Basalt's seven-engine comparison](https://basalt.jgulfo.com) | One RTX 5090 at 400 W, 121 GB system RAM, Qwen3.8-Flash-Next. For conversation and structured output respectively, Basalt reported 188 and 354 tok/s, Strata 146 and 204, and llama.cpp 39 and 39. |
| [Ollama's MLX preview](https://ollama.com/blog/mlx) | Ollama reported 1,851 tok/s for prompt processing and 134 tok/s for generation with Qwen3.5-35B-A3B at int4 in its 0.19 preview on M5 hardware. |
| [Splash's GGUF comparison](https://github.com/incoai/splash#gguf-against-llamacpp) | M5 Pro with a 20-core GPU, 27B model, same UD-Q4_K_M file. Generation reached 16 tok/s in llama.cpp, 27 with MTP enabled and 74 with Splash. More than the drafting method changed between engines. |
| [oMLX 0.8.2 release notes](https://github.com/jundot/omlx/releases/tag/v0.8.2) | A follow-up question on a cached 245K-token document went from 16.4 to 2.9 seconds to the first token. In a different test, eight requests together reached 353.7 tok/s on M5 Ultra with Qwen3.8-27B oQ4e. |

[Video page](README.md) · [My test numbers](tests.md) · [Report a correction](https://github.com/Barty-Bart/local-ai-resources/issues)
