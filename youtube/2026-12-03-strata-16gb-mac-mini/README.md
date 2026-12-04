# I Ran a 125B AI Model on My 16GB Mac Mini (Strata Tested)

[![I Ran a 125B AI Model on My 16GB Mac Mini (Strata Tested)](thumbnail.jpg)](https://www.youtube.com/watch?v=UmCVBvE3FQE)

▶️ **[Watch the video](https://www.youtube.com/watch?v=UmCVBvE3FQE)** (published 2026-12-05)

## What's in here

👉 **[Set it up yourself: the step-by-step guide](SETUP.md)**: follow it by hand, or point your agent (Claude, Codex, a local model) at it

👉 **[Scripts and config files](configs/)**: copy them straight into your own setup

👉 **[My test numbers](tests.md)**: every speed and memory number from the video

👉 **[Read the transcript](transcript.txt)**: everything I say in the video ([.srt subtitles](transcript.srt))

👉 **[Sources and corrections](sources.md)**: where every claim comes from, and anything I got wrong

## Links from the video

I ran a 125 billion parameter AI model (a 66.4 GB file) on a 16 GB Mac mini, and it wrote at 11.5 tokens a second. That's about the same speed as a small 9 GB model in LM Studio (11.8 tok/s) on the same machine.

The trick is Strata, a new free, open-source engine that streams the model from your SSD instead of loading it all into memory. In this video I set it up from scratch, test it head-to-head against LM Studio, show the one setting (the arena) that took it from 5 to 11.5 tok/s, plug it into your other tools, and check whether all that streaming wears out your SSD.

👉 Everything I used (setup guide, arena script, speed test, all my numbers): https://github.com/Barty-Bart/local-ai-resources/tree/main/youtube/2026-12-03-strata-16gb-mac-mini

Links  
- Strata: https://github.com/Niko1221/Strata (tested v0.2.23)  
- LM Studio: https://lmstudio.ai  
- Qwen3.8-Flash-Next (125B): https://huggingface.co/Qwen/Qwen3.8-Flash-Next  
- Inkling-2-Mini (26B): https://huggingface.co/thinkingmachines/Inkling-2-Mini

Chapters  
0:00 A 125B model on a 16 GB Mac mini  
1:30 A new engine: Strata  
2:04 Set it up  
4:49 Test 1: a model that fits  
8:03 Test 2: the 125B model  
9:00 The arena trick  
11:29 Use it in your other tools  
12:09 Is it usable?  
12:37 Does it wear out the SSD?  
13:42 Limits and questions  
15:35 Get my setup

Which Mac do you have? Tell me in the comments how much memory you have and how many tokens a second you get with Strata.

#localai #macmini #llm
