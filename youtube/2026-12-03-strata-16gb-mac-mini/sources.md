# Sources and corrections

Everything in the video comes from my own tests on the Mac mini ([test numbers](tests.md)) or from these public pages. Found a mistake? [Open an issue](https://github.com/Barty-Bart/local-ai-resources/issues).

## The apps
- Strata (free, open source): https://github.com/Niko1221/Strata, downloads at https://github.com/Niko1221/Strata/releases. Tested version 0.2.23. Its first release (0.1.0) was on 24 Sep 2026, and there were 79 releases by 3 Dec 2026 (the release page).
- LM Studio: https://lmstudio.ai. Tested version 0.4.26 with the llama.cpp engine 2.84.0.

## The models
- Qwen3.8-Flash-Next (125B, mixture of experts, about 6B active per word): https://huggingface.co/Qwen/Qwen3.8-Flash-Next. We ran Strata's Q2_0 build (2-bit), which Strata downloads itself.
- Inkling-2-Mini (26.4B, 3.4B active per word; 5.4B counting its three passes through the looped layers): https://huggingface.co/thinkingmachines/Inkling-2-Mini. The file we used in both apps is `Inkling-2-Mini-UD-Q2_K_XL.gguf` from https://huggingface.co/unsloth/Inkling-2-Mini-GGUF.
- Hy4-Flash (220B, about 12B active per word: 11.3B text + 0.43B vision): https://huggingface.co/tencent/Hy4-flash. Mentioned, not tested.

## Other tools mentioned
- Hermes Agent (an agent you can point at Strata's local server): https://github.com/NousResearch/hermes-agent

## Claims and where they come from
- **Strata runs only three model families on a Mac** (Qwen3.8-Flash-Next, Hy4-Flash, Inkling-2-Mini): checked in Strata 0.2.23 itself. This can change with new releases.
- **512 experts, 10 picked per word (plus one shared expert)** for Qwen3.8-Flash-Next: the model card.
- **Active parameters** for each model: their model cards, linked above (checked 5 Dec 2026).
- **About 14 tokens a second on a 32 GB Mac mini**: the developer's own figure, not ours. Strata's Mac notes measure Qwen3.8-Flash-Next Q2_0 on an M4 Mac mini with 32 GB at 14.1 tok/s on a short question and 13.5 on a story, with the experts streamed from the SSD (the table under "Measured on: Apple M4 Mac mini, 32 GB"): https://github.com/Niko1221/Strata/blob/main/docs/MAC.md
- **Strata's server speaks the OpenAI API format**: its More → Serving page in Strata 0.2.23 (ours showed `http://127.0.0.1:47831/v1`).
- **A 16 GB Mac lets the graphics side use about 12 GB by default**: measured, 11.84 GiB before raising the limit.
- **SSD wear counts writes, not reads**: drive lifespan ratings (TBW) are counted in data written.
- **30–40 tokens a second as the minimum for real-time work**: my opinion.
- Every speed, memory and SSD number is ours: see [tests.md](tests.md).

## Corrections
- **The 32 GB Mac mini's 14 tok/s:** in the video I guessed the developer used Strata's default settings. Their notes say the arena was 11.5 to 14.7 GB, so that's a big arena, not the default. With 5.7 to 9.3 GB of arena the same Mac wrote about 8.3 tok/s on a story (same page).
