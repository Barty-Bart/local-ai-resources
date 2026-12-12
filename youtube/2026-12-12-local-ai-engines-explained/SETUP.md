# Which local AI engine should I try?

If you already have a model you like, **keep the file and start with one real prompt**. Work out where you're losing time before changing anything. You can use this guide alongside the [Windows and Linux section](https://youtu.be/l_64sR23yPM?t=771) or the [Mac section](https://youtu.be/l_64sR23yPM?t=796).

👉 [1. Pick a starting point for your computer](#1-pick-a-starting-point)

👉 [2. Work out what's slow](#2-work-out-whats-slow)

👉 [3. Compare two setups on your own prompts](#3-compare-two-setups)

## 1. Pick a starting point

The cartridges in the video stand for software. You can try another engine without taking the graphics card out. Check the engine's supported models first. Some engines include a desktop app and others run a server that your chat app can talk to.

### Windows and Linux

| What I have | What I'd try first | What to check |
| --- | --- | --- |
| A GGUF file on a laptop, NVIDIA or AMD PC | [llama.cpp](https://github.com/ggml-org/llama.cpp) | Pick the build for your GPU and OS. CPU inference also works. Try offloading fewer layers if VRAM is tight. |
| A mixture-of-experts model too big for RAM and VRAM combined | [Strata](https://github.com/Niko1221/Strata) | Check support for that exact model family and format. A fast internal SSD helps when the engine fetches experts during generation. |
| A supported NVIDIA Blackwell GPU or Spark machine | [Basalt by jesdga95](https://github.com/jesdga95/basalt) | Check its platform and model pack requirements. The RTX 3060 in the illustration cannot run this Blackwell engine. |
| Several agents using an NVIDIA server | [vLLM](https://github.com/vllm-project/vllm) or [SGLang](https://github.com/sgl-project/sglang) | Check the supported OS and accelerator stack first. On Windows, check the Linux or WSL requirements before installing. Measure how long each request waits with all your agents active. |

### Apple silicon

| What I have | What I'd try first | What to check |
| --- | --- | --- |
| A GGUF file that already works | [llama.cpp](https://github.com/ggml-org/llama.cpp) | Use Metal. There's no need to download your whole library again. |
| A model that fits in unified memory | [MLX LM](https://github.com/ml-explore/mlx-lm) | Use a compatible MLX version of the model. Renaming a GGUF file won't convert it. |
| An M3 or newer Mac, macOS 26.4+ and slow writing | [Splash](https://github.com/incoai/splash) | Check the desktop app's supported model and drafter pairs. Test a creative prompt as well as a predictable one. |
| A supported mixture-of-experts model too big for memory | [Strata](https://github.com/Niko1221/Strata) | Check the [16 GB Mac mini walkthrough](../2026-12-03-strata-16gb-mac-mini/SETUP.md) for the SSD streaming example. |
| Several agents reusing the same project instructions | [oMLX](https://github.com/jundot/omlx) | Test a new conversation, then repeat the same opening with a different question. Compare the time to the first token. |

## 2. Work out what's slow

- **The model won't load.** Check how much memory the weights and context need together. Try a shorter context or smaller quantization. For a supported mixture-of-experts model, try streaming.
- **There's a long silence before the answer starts.** Time the first token on a document you actually use. For repeated work, measure a fresh prompt and a cached follow-up separately.
- **It starts quickly, then writes slowly.** Measure output tokens per second. Try the same supported model with drafting off and on. Check that the answer still does the job.
- **One request is fine, three get stuck.** Run all three together. Look at the wait for the shortest job as well as the combined throughput.

## 3. Compare two setups

1. Record the engine version, model, file format, quantization, context size and drafting setting. Keep the same file where both engines support it.
2. Load the model and run one warm-up. For an uncached test, start each run with a different short identifier. Keep all other prompt text the same.
3. For reading, ask a question about the same long document. Record the seconds until the first token and check whether the answer is right.
4. For writing, use a separate short story prompt with the same output limit. Record generated tokens per second. Keep reasoning settings as similar as possible.
5. Repeat each test three times and take the middle result. Keep the outputs so you can compare accuracy and style too.

If one setup needs a different format, record the difference alongside the result. That's what happened in [my RTX Spark tests](tests.md#rtx-spark).
