# 10 GitHub projects to replace paid AI tools

Choose a task and follow the project link in the first column. ComfyUI appears twice because it uses different models for images and video.

For chat, research, automation and coding, start by loading **Qwen3.8-27B** in [LM Studio](https://lmstudio.ai). If memory is tight, try a smaller model first. Handy, ComfyUI, Voicebox and ACE-Step can each run independently.

## Tools and recommended models

| Job | Recommended model | Why |
|---|---|---|
| [Handy](https://github.com/cjpais/Handy) | [Parakeet Unified English 0.6B](https://huggingface.co/nvidia/parakeet-unified-en-0.6b) | For English dictation, choose it in Handy’s Models tab. For other supported European languages, try [Parakeet TDT v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3). |
| [Open WebUI](https://github.com/open-webui/open-webui) | [Qwen3.8-27B, Q4_K_M](https://huggingface.co/lmstudio-community/Qwen3.8-27B-GGUF) | Load it once in [LM Studio](https://lmstudio.ai) and start the local server. Reuse it for the other Qwen tasks below. |
| [ComfyUI · images](https://github.com/Comfy-Org/ComfyUI) | [FLUX.2 klein 9B](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B) | Use it to generate images, edit photos or combine references. Try [klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) for less memory or [Z-Image Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) for quick text-to-image drafts. |
| [ComfyUI · video](https://github.com/Comfy-Org/ComfyUI) | [MiniMax H3](https://huggingface.co/Comfy-Org/MiniMax-H3) with the 8-step Turbo LoRA | Use it for a quick preview with sound. Try [Wan 2.2 TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) for silent clips with lower memory use in the test below. |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Qwen3.8-27B | [SearXNG](https://github.com/searxng/searxng) finds pages and [Firecrawl](https://github.com/firecrawl/firecrawl) extracts text for the daily brief. |
| [Voicebox](https://github.com/jamiepine/voicebox) | [Qwen3-TTS 1.7B Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) | For voice cloning, start with a clean sample of your own voice and its exact transcript. |
| [Vane](https://github.com/ItzCrazyKns/Vane) | Qwen3.8-27B | Pair it with the bundled SearXNG for answers with sources. |
| [n8n](https://github.com/n8n-io/n8n) | Qwen3.8-27B | Let the model classify incoming messages. Use ordinary workflow steps for routing. |
| [ACE-Step](https://github.com/ACE-Music/ACE-Step-1.5) | [ACE-Step 1.5 Turbo](https://github.com/ACE-Music/ACE-Step-1.5) | Start with 8 steps and a 60-second instrumental. |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | Qwen3.8-27B | Connect the coding agent to LM Studio. Try a simple game or website prompt. |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Qwen3.8-27B through Hermes | The agent writes HTML. HyperFrames renders the animation. |

## Which video model should you try?

These measurements come from one text-to-video test on an ASUS ProArt P16 with 128 GB of memory. The prompt described a golden retriever running on a beach at sunrise. Each clip lasted about five seconds. Times include model loading. The resolutions differ, so these are examples for each setting.

| Model | Resolution | Generation time | Peak GPU memory | Audio |
|---|---|---|---|---|
| MiniMax H3 Turbo, 8 steps | 864 × 480 | 2 min 34 s | 38.5 GB | Yes |
| MiniMax H3, 20 steps | 864 × 480 | 5 min 32 s | 38.5 GB | Yes |
| Wan 2.2 TI2V-5B | 1280 × 704 | 5 min 36 s | 29.8 GB | No |
| Kandinsky 5 Lite | 768 × 512 | 16 min 36 s | 30.9 GB | No |

Try **H3 Turbo** for previews with sound. **Wan** produced the highest resolution in this test and used the least GPU memory. **Kandinsky** gave the beach scene particularly natural lighting, though it took the longest.

## Before you start

- For English dictation, install Handy and choose Parakeet in the app. No separate chat model is required.
- In ComfyUI, open a template matching the chosen model and follow the download prompts.
- Model download size and memory use differ. Leave room for the application and context window.
- Web search still needs an internet connection. Check each model’s terms before commercial use and use only voices you have permission to use.
