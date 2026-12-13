# How to Train Your Own AI for Beginners (Inkling 2 Mini Base)

[![How to Train Your Own AI for Beginners (Inkling 2 Mini Base)](thumbnail.jpg)](https://www.youtube.com/watch?v=lSitAYbkvHk)

▶️ **[Watch the video](https://www.youtube.com/watch?v=lSitAYbkvHk)** · 13 December 2026

This video teaches you how to train an AI model, from the basic ideas to a real training run. It covers what a raw model is, what each kind of training does, when training is worth it, how to get your data ready, what hardware you need, and how to train at home or in the cloud.

The example is Inkling 2 Mini Base, a raw model. It has read a huge amount of text, but nobody has taught it to chat. Ask it a question and it may carry on writing a quiz instead of answering. I trained it on a laptop to answer like the support desk of a made-up online shop.

This folder has the guides, scripts and practice data, so you can follow along or run it yourself.

| If you want to | Open |
|---|---|
| Do it yourself on an NVIDIA RTX card | [RTX guide](FINE-TUNE-RTX.md) |
| Know what's possible on a Mac | [Mac guide](FINE-TUNE-MAC.md) |
| Find free training data on Hugging Face | [Dataset links](#free-datasets-on-hugging-face) |
| See the results, with answers before and after | [Results](tests.md) |
| Get the scripts and the practice data | [fine-tune folder](fine-tune/) |
| Check where the claims come from, and what I got wrong | [Sources and corrections](sources.md) |
| Read the video | [Transcript](transcript.txt), or the [subtitle file with times](transcript.srt) |

**Hardware I used:** ASUS ProArt P16 (NVIDIA RTX Spark, 128 GB RAM)

## What I did, in short

1. **Installed the tools.** Three free tools, written in Python, do the work: Transformers runs the model, PEFT adds the small trainable part, and TRL runs the training.
2. **Downloaded the model.** It's one 20 GB file from Hugging Face.
3. **Asked it test questions first.** That gave me the "before" answers.
4. **Wrote practice conversations.** Claude wrote a script that makes them. The shop, the customers and the orders are all invented.
5. **Trained it.** The big model stayed locked. Only a small add-on file, called a LoRA adapter, learned from the examples.
6. **Asked the same questions again.** None of them were in the practice conversations.
7. **Fixed the examples and repeated.** Each wrong answer showed me what the examples were missing. I did three runs.

## What happened

| | Run 1 | Run 2 | Run 3 |
|---|---:|---:|---:|
| Practice conversations | 140 | 194 | 248 |
| Times through them | 3 | 2 | 2 |
| Training time | 17 min 7 s | 16 min 10 s | 20 min 49 s |
| Test questions right | 7 of 8 | 13 of 14 | 17 of 18 |
| What it got wrong | Accepted a return after 41 days (the limit is 30) | Re-sent a parcel after 3 days (the rule is 7) | Accepted a hammock that had been used |

The test got longer each time, so don't read the scores as a straight race. [The results page](tests.md) explains why.

**The same question, before and after run 3:**

> I've had this tent for 41 days, never opened it. Can I return it?

| Before | After |
|---|---|
| "A. Yes — it is still within the 30-day return window. B. Yes — only if I have the original packaging. C. No — it is past the 30-day return window…" and so on, like an exam paper. This is the second of three tries. | "Unused items can come back within 30 days. You're at 41, so you're past the window and I can't accept it. Sorry about that. Next step: if the tent has a fault, send a photo and I'll replace it free." |

The trained part is a 30 MB file. The 20 GB model underneath didn't change.

## Free datasets on Hugging Face

These are the three from the video (13:44). I didn't use them in my own runs, which only used the made-up shop conversations.

| Dataset | What it teaches | Licence |
|---|---|---|
| [UltraChat 200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k) | General chat, taking turns | MIT |
| [Hermes Function Calling](https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1) | Using tools and replying in strict JSON | Apache 2.0 |
| [OpenThoughts 114k](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k) | Step-by-step reasoning in maths, code and logic | Apache 2.0 |

**Want something else?** [Browse all datasets on Hugging Face](https://huggingface.co/datasets). Before you download one:

1. Check the licence. Apache 2.0 and MIT are safe places to start.
2. Look for real downloads and likes.
3. Check when it was last updated.
4. Open the dataset viewer and read about 20 random rows yourself.

## Before you start

**Training this model the way I did needs about 51 GB of GPU memory, so allow 60 GB.** A 24 GB card can run a smaller copy of the model and a 32 GB card can run the official file, but neither can run the scripts here. The [RTX guide](FINE-TUNE-RTX.md#1-check-your-graphics-card) shows what each size of card can do and the cheap ways round it.

## Chapters

| Time | Topic |
|---|---|
| 00:00 | Intro |
| 01:14 | What a base model is |
| 03:40 | What pre-training leaves out |
| 05:37 | LoRA, QLoRA and the other fine-tuning words |
| 07:27 | Which kind of training you need |
| 09:49 | Fine-tune it, or look it up? |
| 11:14 | Getting your own data ready |
| 13:44 | Open datasets you can use |
| 15:16 | What hardware you need |
| 16:45 | My three training runs |
| 20:08 | Training in the cloud |
| 22:16 | Choosing your starting model |

## Links from the video

- [Inkling 2 Mini Base on Hugging Face](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base) and [the launch post](https://thinkingmachines.ai/news/inkling-2-mini-base/)
- [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini), the finished chat version
- Smaller versions for running it: [GGUF files](https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF) and [a 4-bit MLX version for Mac](https://huggingface.co/pratikgx/Inkling-2-Mini-Base-MLX-4bit)
- Training in the cloud: [Tinker Cookbook](https://github.com/thinking-machines-lab/tinker-cookbook) and [Tinker prices](https://tinker-docs.thinkingmachines.ai/tinker/models/models_and_pricing/)
- [The $35 training run by drost-ai](https://github.com/drost-ai/finetune-inkling-2-mini)
