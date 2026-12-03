# Sources and corrections

Everything in the video comes from my own tests on the Mac mini ([test numbers](tests.md)) or from these public pages. Found a mistake? [Open an issue](https://github.com/Barty-Bart/local-ai-resources/issues).

## The apps
- Strata (free, open source): https://github.com/Niko1221/Strata, downloads at https://github.com/Niko1221/Strata/releases. Tested version 0.2.23.
- LM Studio: https://lmstudio.ai. Tested version 0.4.26 with the llama.cpp engine 2.84.0.

## The models
- Qwen3.8-Flash-Next (125B, mixture of experts): https://huggingface.co/Qwen/Qwen3.8-Flash-Next. We ran Strata's Q2_0 build (2-bit), which Strata downloads itself.
- Inkling-2-Mini (26B, about 3.5B active per word): https://huggingface.co/thinkingmachines/Inkling-2-Mini. The file we used in both apps is `Inkling-2-Mini-UD-Q2_K_XL.gguf` from https://huggingface.co/unsloth/Inkling-2-Mini-GGUF.
- Hy4-Flash (220B): https://huggingface.co/tencent/Hy4-flash. Mentioned, not tested.

## Claims and where they come from
- **Strata runs only three model families on a Mac** (Qwen3.8-Flash-Next, Hy4-Flash, Inkling-2-Mini): checked in Strata 0.2.23 itself. This can change with new releases.
- **512 experts per layer, about 10 picked per word** for Qwen3.8-Flash-Next: from Strata's documentation of the model.
- **About 14 tokens a second on a 32 GB Mac mini**: the developer's own figure, not ours.
- **SSD wear counts writes, not reads**: drive lifespan ratings (TBW) are counted in data written.
- **30–40 tokens a second as the minimum for real-time work**: my opinion.
- Every speed, memory and SSD number is ours: see [tests.md](tests.md).

## Corrections
None yet.
