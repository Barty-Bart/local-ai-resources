# Sources and corrections: Local AI Explained: The Full Beginner Course (Master In 25 Minutes)

Every claim in the video, with where it comes from. Checked 13 November 2026.

## Corrections

- **M6 Mac mini memory bandwidth (06:45).** I said 153 GB/s. The right figure is 170 GB/s. 153 GB/s is the M5 chip.
  Source: [Apple Newsroom, Mac mini with M6 and M5 Pro](https://www.apple.com/newsroom/2026/08/apple-unveils-a-more-powerful-mac-mini-featuring-the-all-new-m6-and-m5-pro/)
- **Top speed for Llama 3.1 8B on that Mac mini (08:33).** I said 153 divided by 4.9, about 31 tokens a second. With the right bandwidth it is 170 divided by 4.9, about 35 tokens a second. It is still a ceiling, and real speed comes in a bit under it.
  Source: same Apple page as above.
- **The 59% drop on long documents (11:17).** I said a 4-bit copy of a bigger Llama dropped about 59% on a test with very long documents. To be exact: it was Llama 3.1 70B, shrunk with one 4-bit method (BNB-nf4), on OneRuler, a long-context retrieval test of up to 128K tokens. Other 4-bit methods dropped far less.
  Source: [Does quantization affect models' performance on long-context tasks? (arXiv:2505.20276)](https://arxiv.org/abs/2505.20276)
- **The agent recovery study (12:29).** I said one of the steps, "like a web search", came back with an error. The test was not web search. It was BFCL v4 Multi-Turn, where models make function and API calls. The numbers measure how often a model still finishes after at least one failed tool call. The roughly 20% and more than 50% are read off a chart in the paper.
  Source: [Robust Tool Use via Fission-GRPO (arXiv:2601.15625)](https://arxiv.org/abs/2601.15625)
- **GPT-OSS 20B download size (19:14).** I said it is a 14 GB download. In LM Studio it is about 12 GB (12.1 GB for both the GGUF and MLX files). About 14 GB (13.8 GB) is OpenAI's original weights file.
  Sources: [lmstudio-community/gpt-oss-20b-GGUF](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF), [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- **GPT-OSS 120B size (19:21).** I said it is a 65 GB model. In LM Studio it is about 63 GB (63.4 GB). 65 GB is OpenAI's original file.
  Source: [lmstudio-community/gpt-oss-120b-GGUF](https://huggingface.co/lmstudio-community/gpt-oss-120b-GGUF)
- **oMLX "faster than LM Studio" (23:25).** Right after quoting the oMLX team, I said that for some models it is faster than LM Studio. The oMLX team does not make that claim, and their benchmarks page has no LM Studio comparison. It comes from a user quote on their site. Treat it as what some users report.
  Source: [omlx.ai](https://omlx.ai)
- **The half a gigabyte per billion weights rule (23:45).** This rule runs a bit low. The common 4-bit GGUF files (Q4_K_M) use about 4.9 bits per weight, so about 0.6 GB per billion weights. "8B is about 5 GB" still holds, and a 27B model at Q4_K_M is about 16 to 17 GB.
  Source: [lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF](https://huggingface.co/lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF/tree/main) (4.92 GB for 8.03 billion weights)

## Sources

### Open-weight models and how they compare

- Artificial Analysis scores put the newest Claude and Gemini models well above the best open-weight models. Kimi K3.1 Pro is the highest-ranked open-weight model there.
  [Artificial Analysis models](https://artificialanalysis.ai/models), [open-weight models](https://artificialanalysis.ai/models/open-source)
- Kimi K3.1 Pro has about 2.8 trillion weights (104 billion active), and its files total about 1.56 TB. That is about 3 times the 512 GB of the biggest Mac Studio.
  [moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)

### Llama 3.1 and tokens

- Meta trained Llama 3.1 on over 15 trillion tokens. Llama 3.1 came out in July 2024.
  [Introducing Llama 3.1, Meta AI](https://ai.meta.com/blog/meta-llama-3-1/)
- A token is about three quarters of a word (100 tokens is about 75 words).
  [What are tokens and how to count them, OpenAI Help Center](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- Llama 3.1 has a 128K-token context limit.
  [Llama 3.1 8B config.json](https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct/blob/main/config.json), [Ollama llama3.1 tags](https://ollama.com/library/llama3.1/tags)

### File sizes

- The 4-bit GGUF (Q4_K_M) of Llama 3.1 8B is about 4.9 GB.
  [lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF](https://huggingface.co/lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF/tree/main), [Ollama llama3.1 tags](https://ollama.com/library/llama3.1/tags)
- The 4-bit MLX version is about 4.5 GB.
  [mlx-community/Meta-Llama-3.1-8B-Instruct-4bit](https://huggingface.co/mlx-community/Meta-Llama-3.1-8B-Instruct-4bit/tree/main)
- The 8-bit version is about 8.5 GB.
  [lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF](https://huggingface.co/lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF/tree/main), [mlx-community/Meta-Llama-3.1-8B-Instruct-8bit](https://huggingface.co/mlx-community/Meta-Llama-3.1-8B-Instruct-8bit)
- The original 16-bit release is about 16 GB: 8 billion weights at 2 bytes each.
  [Llama 3.1 8B Instruct (mirror of Meta's files)](https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct)
- Llama 3.1 405B is a 243 GB download at Q4_K_M in Ollama. The Q4_K_M GGUF on Hugging Face is a little bigger, about 246 GB.
  [Ollama llama3.1 tags](https://ollama.com/library/llama3.1/tags)

### Context and memory

- Each token of context takes about 128 KB for Llama 3.1 8B. That works out from the model's settings: 2 (keys and values) x 32 layers x 8 KV heads x 128 x 2 bytes. So 8K tokens is about 1 GB, 16K is about 2 GB, and 32K is about 4 GB.
  [Llama 3.1 8B config.json](https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct/blob/main/config.json)

### Hardware

- The base Mac mini with M6 starts at $899 with 16 GB of memory (up to 32 GB). Its GPU has a Neural Accelerator in each core. Apple says it is up to 4.8 times faster than the M4 Mac mini at LLM prompt processing in LM Studio, from Apple's own testing.
  [Apple Newsroom, Mac mini with M6 and M5 Pro](https://www.apple.com/newsroom/2026/08/apple-unveils-a-more-powerful-mac-mini-featuring-the-all-new-m6-and-m5-pro/)
- The Mac Studio with M5 Ultra goes up to 512 GB of memory at 1.2 TB/s.
  [Apple Newsroom, Mac Studio with M5 Max and M5 Ultra](https://www.apple.com/newsroom/2026/08/apple-introduces-new-mac-studio-with-m5-max-and-m5-ultra/)
- The 512 GB Mac Studio starts at $22,299.
  [TechRepublic](https://www.techrepublic.com/article/news-apple-mac-studio-512gb-ram-price-specs/)
- The Mac Studio with M3 Ultra can be configured with up to 512 GB.
  [Apple Newsroom, March 2025](https://www.apple.com/newsroom/2025/03/apple-unveils-new-mac-studio-the-most-powerful-mac-ever/)
- NVIDIA DGX Spark has 128 GB of memory at 273 GB/s.
  [NVIDIA DGX Spark](https://www.nvidia.com/en-us/products/workstations/dgx-spark/)
- The 128 GB DGX Spark now costs $6,950.
  [The Register](https://www.theregister.com/a/5300622)
- The RTX 5090 has 32 GB of memory at 1,792 GB/s.
  [NVIDIA GeForce graphics card comparison](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/)

### Quantization studies

- 8-bit copies lost almost nothing (about 0.8%). Most 4-bit methods lost a few percent on average, with the worst case much bigger.
  [arXiv:2505.20276](https://arxiv.org/abs/2505.20276)
- 4-bit copies of small Llama models (Llama 3.2 1B and 3B, Llama 3.1 8B) lost about 11% on average on hard maths problems (the MATH set).
  [Quantization Meets Reasoning (arXiv:2501.03035)](https://arxiv.org/abs/2501.03035)
- LM Studio's guide says to pick a 4-bit option or higher if your machine can run it.
  [Download an LLM, LM Studio Docs](https://lmstudio.ai/docs/app/basics/download-model)

### Small models and failed steps

- Qwen3 8B finished only about 20% of tasks after a failed step, and Claude Sonnet 4 finished more than half. See the correction above for what the test measured.
  [arXiv:2601.15625](https://arxiv.org/abs/2601.15625)

### Formats and engines

- GGUF is llama.cpp's format. llama.cpp is free and open source (MIT) and runs on NVIDIA and AMD GPUs and on Apple silicon.
  [llama.cpp on GitHub](https://github.com/ggml-org/llama.cpp)
- MLX is Apple's framework for machine learning on Apple silicon, from Apple's machine learning research team.
  [MLX on GitHub](https://github.com/ml-explore/mlx)

### LM Studio

- LM Studio runs models on Mac, Windows and Linux with llama.cpp, and also runs MLX on Apple silicon Macs. It can serve local models as a server.
  [LM Studio Docs](https://lmstudio.ai/docs/app)
- LM Studio is free to download.
  [LM Studio download](https://lmstudio.ai/download)
- You set the context length when you load a model.
  [lms load, LM Studio Docs](https://lmstudio.ai/docs/cli/local-models/load)
- A short document goes into the chat in full. A long one uses retrieval, which picks out the relevant parts. You can attach .pdf, .docx and .txt files.
  [Chat with Documents, LM Studio Docs](https://lmstudio.ai/docs/app/basics/rag)
- The LM Studio homepage also offers Bionic. Bionic is LM Studio's own agent app for open models, not the main LM Studio app.
  [lmstudio.ai](https://lmstudio.ai)

### Pi

- Pi describes itself as a minimal agent harness. It is free and open source (MIT).
  [pi.dev](https://pi.dev)
- Pi's site says that if you need a command, tool or workflow, you can ask Pi to build it.
  [pi.dev](https://pi.dev)
- Pi does not show permission popups before it acts.
  [pi.dev](https://pi.dev)
- The one-line installer also installs Node and npm if they are missing.
  [pi.dev install script](https://pi.dev/install.sh)
- Pi's docs show how to add LM Studio as a model provider.
  [Pi Custom Models docs](https://cdn.jsdelivr.net/npm/@earendil-works/pi-coding-agent@0.81.1/docs/models.md)

### Brave Search API

- The Search plan includes $5 in free credits every month, at $5 per 1,000 requests. That is where my "about 1,000 searches" comes from. Brave asks for a card to prevent abuse. The page banner also mentions up to $20 in free calls a month.
  [Brave Search API](https://brave.com/search/api/)

### Other apps

- Ollama is free and open source (MIT).
  [Ollama on GitHub](https://github.com/ollama/ollama)
- oMLX is free and open source (Apache 2.0) and runs only on Apple silicon Macs.
  [oMLX on GitHub](https://github.com/jundot/omlx)
- oMLX keeps the conversation's KV cache on your SSD when memory fills up.
  [oMLX on GitHub](https://github.com/jundot/omlx)
- The oMLX site says time to first token drops from 30 to 90 seconds to under 5 seconds on long contexts.
  [omlx.ai](https://omlx.ai)
- oQ, oMLX's own quantization, is mixed precision. It spends extra bits where they help most while keeping the size close to the level you pick. This is the oMLX team's claim.
  [oQ: oMLX Quantization](https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md)
- oMLX can pick up the models in your LM Studio folder.
  [omlx.ai](https://omlx.ai)

## Measured on my own machines

- On the 16 GB Mac mini I tested, macOS kept about 4 GB of memory for itself. That left about 12 GB for the model and the conversation.
