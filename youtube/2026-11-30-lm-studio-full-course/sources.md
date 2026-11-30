# Sources and corrections: LM Studio Explained: The Beginner Course (Full Course)

Every claim in the video, with where it comes from. Checked 29 Nov 2026.

## Corrections

**08:09 Developer Mode and Model Server.**
I said you need Developer Mode turned on, or you won't see Model Server.
In the current LM Studio, Model Server is in the sidebar either way. Developer Mode (Settings > Developer) adds the advanced options.
Source: https://lmstudio.ai/docs/app/user-interface/modes

**11:39 "Qwen 3.8 is the latest version of this family."**
Qwen3.8 is the newest open-weight Qwen you can download. Alibaba announced Qwen4-Max on 16 Nov 2026, but it is API-only, so you can't run it locally.
Sources: https://huggingface.co/Qwen/Qwen3.8-27B and https://www.constellationr.com/insights/news/alibaba-releases-qwen4-max

**14:45 "Another 20 to 50% on top" of the model weights for a conversation.**
That rule of thumb only holds for small and medium context lengths. The memory a conversation needs grows with the context length. At 131K tokens, I measured 5.3 GB on top of a 6.55 GB model, about 80% extra.
Source: my own measurement, below under "Measured on my own machines".

**15:24 Gemma 4 E2B at 4-bit is "4.37 gig".**
Close, but the published sizes are a little lower: 4.34 GB for the MLX 4-bit files on Hugging Face, and 4.20 GB on LM Studio's model page. Call it about 4.3 GB.
Sources: https://huggingface.co/lmstudio-community/gemma-4-E2B-it-MLX-4bit and https://lmstudio.ai/models/gemma-4

**23:11 Cloud tools like Claude Code or Codex run at "100 plus tokens a second".**
That was a rough guess. Neither Anthropic nor OpenAI publishes a tokens-per-second figure for these tools. Treat it as approximate. Local speed depends on the model and your hardware.

**30:42 Brave Search API free credit.**
Right: you get $5 of free credit a month, and searches cost $5 per 1,000, so that's about 1,000 searches. What I didn't say: Brave asks for a credit card when you sign up.
Source: https://brave.com/search/api/

**35:14 "Firecrawl, another free repo that you can run locally."**
Firecrawl is open source (AGPL-3.0) and you can run it locally or self-host it. Two catches: its search feature goes through Firecrawl Cloud, and by default a page that won't load locally is fetched through Firecrawl Cloud too.
Source: https://github.com/firecrawl/firecrawl

**41:22 "OpenClaw is actually built on Pi Agent."**
OpenClaw started on Pi's agent, but it now runs its own runtime with no external agent framework.
Sources: https://docs.openclaw.ai/pi and https://github.com/openclaw/openclaw

## Sources

### LM Studio, the app

- LM Studio is free to use, at home and at work, with no form to fill in. It runs on Mac, Windows and Linux.
  https://lmstudio.ai/blog/free-for-work
  https://lmstudio.ai/docs/app/system-requirements
- The LM Studio site now leads with LM Studio Bionic, their agent app. The download page offers both Bionic and LM Studio.
  https://lmstudio.ai/
  https://lmstudio.ai/download
- LM Studio hosts open models (Kimi K3, GLM 5.3, DeepSeek V4 Flash and more) for paid Bionic plans: Bionic+ at $20 a month and Pro at $100 a month. There is also a Free plan.
  https://lmstudio.ai/pricing
- The engines live in Settings > Runtime: llama.cpp for GGUF models and LM Studio MLX for MLX models. They get frequent updates, especially when new models come out.
  https://lmstudio.ai/blog/lmstudio-v0.3.9
  https://lmstudio.ai/changelog/lmstudio
- The local server is OpenAI-compatible. The base URL is http://localhost:1234/v1.
  https://lmstudio.ai/docs/developer/openai-compat

### Models

- Qwen3.8-27B: the 4-bit MLX version is about 16 GB (16.1 GB).
  https://huggingface.co/Qwen/Qwen3.8-27B
  https://huggingface.co/lmstudio-community/Qwen3.8-27B-MLX-4bit
  https://lmstudio.ai/models/qwen3.8
- Gemma is Google's family of open-weight models (Apache 2.0).
  https://gemma.ai/models/gemma-4/model-card/
- Gemma 4 12B takes text, images and audio.
  https://gemma.ai/models/gemma-4/model-card/
- LM Studio's 4-bit (Q4_K_M) Gemma 4 12B is about 7.4 GB.
  https://huggingface.co/lmstudio-community/gemma-4-12b-it-GGUF
  https://lmstudio.ai/models/gemma-4
- Gemma 4 E2B and E4B are small models built for phones, edge devices and laptops.
  https://gemma.ai/models/gemma-4/model-card/
- Gemma 4 12B has a 256K context window (262,144 tokens).
  https://gemma.ai/models/gemma-4/model-card/
- Small models (under about 10B) often struggle with coding and tool use. That one is my own experience. LM Studio also says some models work better than others for agent tasks.
  https://lmstudio.ai/blog/claudecode

### Plugins and MCP

- LM Studio ships rag-v1 (chat with your documents) and js-code-sandbox (runs JavaScript and TypeScript in a sandbox).
  https://lmstudio.ai/lmstudio/rag-v1
- You add MCP servers by editing mcp.json in LM Studio.
  https://lmstudio.ai/docs/app/mcp
- The official MCP servers list includes Filesystem, Memory and Sequential Thinking.
  https://github.com/modelcontextprotocol/servers
- Brave has an official Brave Search MCP server, set up with npx and your Brave API key.
  https://github.com/brave/brave-search-mcp-server

### Web search and scraping

- Brave Search API: $5 free credit a month, $5 per 1,000 requests, card required.
  https://brave.com/search/api/
- SearXNG is a free, self-hosted metasearch engine. In its default settings, DuckDuckGo, Wikipedia and Mojeek are on, and Google, Bing and Brave are off (you can switch them on).
  https://docs.searxng.org/
  https://github.com/searxng/searxng/blob/master/searx/settings.yml
- Firecrawl crawls and scrapes web pages and can run on your own machine.
  https://github.com/firecrawl/firecrawl

### LM Link

- LM Link shares your models between your own devices on one LM Studio account. It is built on Tailscale, end-to-end encrypted, in Preview and free during Preview. The Free plan covers up to 5 devices.
  https://lmstudio.ai/link
  https://lmstudio.ai/docs/lmlink/basics/faq
  https://lmstudio.ai/docs/cli/link/link-enable
  https://lmstudio.ai/pricing

### Other tools

- oMLX is another way to run models on Apple Silicon, managed from the macOS menu bar.
  https://github.com/jundot/omlx
- Pi is a minimal agent harness.
  https://pi.dev
- Pi connects to LM Studio as a custom provider in models.json, with a base URL ending in /v1 (for LM Studio: http://localhost:1234/v1).
  https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md
- Hermes Agent (Nous Research) and OpenClaw both let you plug in your own model, including LM Studio.
  https://github.com/NousResearch/hermes-agent
  https://lmstudio.ai/docs/integrations/hermes
  https://docs.openclaw.ai/providers/lmstudio

## Measured on my own machines

Mac Studio M3 Ultra, 512 GB, running Qwen 3.5 9B at 4-bit (Q4_K_M) in LM Studio:

- Model weights: 6.55 GB.
- Total memory at a 131,072-token context: 11.85 GB. So the context added 5.3 GB.
- Speed: 79.4 to 79.8 tokens per second over three runs.
