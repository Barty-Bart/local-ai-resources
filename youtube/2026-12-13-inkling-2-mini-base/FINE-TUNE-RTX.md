# Fine-tune Inkling 2 Mini Base on an RTX card

This is the exact process I used, written so you can follow it one step at a time. You'll type commands into a terminal, but you won't have to write any code.

1. [Check your graphics card](#1-check-your-graphics-card)
2. [Set up Linux and Python](#2-set-up-linux-and-python)
3. [Get the files and install the tools](#3-get-the-files-and-install-the-tools)
4. [Download the model](#4-download-the-model)
5. [Ask the raw model some questions](#5-ask-the-raw-model-some-questions)
6. [Look at the training data](#6-look-at-the-training-data)
7. [Train it](#7-train-it)
8. [Test it again](#8-test-it-again)
9. [Fix the data and repeat](#9-fix-the-data-and-repeat)
10. [Use your own data](#10-use-your-own-data)

## 1. Check your graphics card

The model is a 20 GB download, but it unpacks to its full size for training. The training peaked at about 51 GB of GPU memory. Allow 60 GB, because the system and the driver need some too. That's the number to compare with your card.

| GPU memory | Can it run this training? | What I'd do |
|---|---|---|
| 80 GB or more, such as an RTX PRO 6000 (96 GB) or a machine with 128 GB of shared memory | Yes, there's room | Follow this guide. I used an ASUS ProArt P16 laptop with an RTX Spark chip and 128 GB of memory shared between the processor and the GPU. |
| 64 GB of shared memory | Very tight. Windows or Linux needs some of it too. I haven't tested it. | Rent a GPU instead |
| 24 GB or 32 GB, such as an RTX 3090, 4090 or 5090 | No | Train in the cloud, then run the result at home |
| 8 GB to 16 GB | No | Train in the cloud |

The scripts that ask the questions load the same full-size model, so a smaller card can't run those either. A 24 GB card can still run a smaller 4-bit copy of the model, and a 32 GB card can run the official file, in [other apps](README.md#links-from-the-video).

**"Can't I squeeze it to 4-bit?"** 4-bit means storing each number with less detail to save space. Training that way is called QLoRA, and it's the usual trick for smaller cards. I tried loading this model in 4-bit afterwards with the standard tool, bitsandbytes. It still took **48 GB**. Most of this model sits in parts that bitsandbytes doesn't shrink. So the normal 4-bit switch won't make it fit. Other tools may manage it, but I haven't tested any.

**Two ways to train without a big card:**

- **Rent a cloud GPU with 80 GB.** You get a Linux machine by the minute. In step 2, skip the Windows part and follow the rest. Then carry on with this guide on that machine. Copy the `lora` folder home when you finish, then switch the machine off so you stop paying. I haven't run it on a rented machine myself.
- **Use Tinker.** Thinking Machines, who made this model, run the GPUs and you pay for the text you train on. A token is a small piece of text, often part of a word. Training was $0.75 per million tokens when I checked on 12 December 2026. My last run was 66,234 tokens, which works out at about 5 cents. Tinker uses its own scripts, so start with the [Tinker Cookbook](https://github.com/thinking-machines-lab/tinker-cookbook).

## 2. Set up Linux and Python

You also need about 40 GB of free disk space, an up-to-date NVIDIA driver and Python 3.12.

**On Windows,** open PowerShell as administrator and install Linux inside Windows (it's called WSL):

```
wsl --install -d Ubuntu-24.04
```

Restart if it asks, then open **Ubuntu** from the Start menu. Every command from here goes in that window.

**On Linux,** open a terminal.

Check that Linux can see your graphics card:

```
nvidia-smi
```

You should see your card's name and how much memory it has. If you get an error, update the NVIDIA driver in Windows and try again.

Then install Python's helper tools:

```
sudo apt update
sudo apt install -y python3-venv git
```

## 3. Get the files and install the tools

Download this repo and go into the training folder:

```
git clone https://github.com/Barty-Bart/local-ai-resources.git
cd local-ai-resources/youtube/2026-12-13-inkling-2-mini-base/fine-tune
```

Make a private space for the Python tools, so they can't upset anything else on your computer:

```
python3 -m venv env
source env/bin/activate
```

Install the same versions I used:

```
pip install -r requirements.txt
```

| Tool | What it does |
|---|---|
| PyTorch | Does the maths on your graphics card |
| Transformers | Loads the model and gets answers from it |
| PEFT | Adds the small trainable part, the LoRA |
| TRL | Runs the training |

If that ever installs something that doesn't work together, use my full list instead. It has the exact version of every package I had: `pip install -r requirements.lock.txt`

If you close the window and come back later, go to the `fine-tune` folder and run `source env/bin/activate` again.

## 4. Download the model

```
hf download thinkingmachines/Inkling-2-Mini-Base --local-dir model
```

It's about 20 GB, so it can take a while. It's free, the licence is Apache 2.0 and you don't need an account.

## 5. Ask the raw model some questions

Do this before training, so you have something to compare with.

```
python ask.py before
```

It asks the 18 questions in `tests.json` and saves the answers in `before.json`. Loading took between 24 seconds and nearly 3 minutes for me.

Expect strange answers. You'll see quizzes, fake web pages and the question repeated back to you. Nobody has taught this model to have a conversation yet. `\n` in the file just means a new line.

## 6. Look at the training data

Open `train.jsonl`. Each line is one practice conversation:

```json
{"messages": [
  {"role": "system", "content": "You are the support desk for an online shop. Policy: ..."},
  {"role": "user", "content": "The yoga mat isn't my style. Got it 38 days ago, unopened."},
  {"role": "assistant", "content": "Unused items can come back within 30 days. You're at 38, so you're past the window and I can't accept it. ..."}
]}
```

I've spread it over several lines here so it's easier to read. In the file, each conversation is on a single line.

- `system` is the shop's rules.
- `user` is the customer.
- `assistant` is the answer I want the model to learn.

There are 248 conversations. 198 are about the shop and 50 are simple everyday questions, such as "What is the capital of Japan?". The everyday ones teach it to answer briefly and stop.

It's all invented. Claude wrote `make_data.py`, which builds the file. Run `python make_data.py` and you'll get exactly the same data.

Check the file before you train:

```
python train.py --check
```

You should see `248 examples, longest 206 tokens, 33,117 tokens per pass, 66,234 over 2 passes`.

## 7. Train it

```
python train.py
```

A line appears after each step. My last run had 124 steps of about 10 seconds each and took just under 21 minutes. Your card may be faster or slower.

What the script is doing:

- **The big model stays locked.** Only 7.6 million new numbers are trained, next to the model's 26.4 billion.
- **It learns only from the answers.** It reads the rules and the customer's message, but it only practises writing the answer.
- **The `loss` number is how far off its guess was.** It jumps around, and that's normal with so few examples. Look for it to drift down over the run.

When it says `SAVED`, you have a `lora` folder. The file inside is about 30 MB, and that's your fine-tune.

<details>
<summary>The exact settings</summary>

| Setting | Value |
|---|---|
| Method | 16-bit LoRA on the attention layers of the language part |
| LoRA size (rank / alpha / dropout) | 16 / 32 / 0 |
| Passes through the data | 3 in run 1, 2 in runs 2 and 3 |
| Examples per step | 4 (one at a time, added up) |
| Learning rate | 0.0002, 5 warm-up steps, then straight down to zero |
| Memory saving | Gradient checkpointing on |
| Random seed | 7 |
| Chat layout | The official Inkling 2 Mini layout, with thinking set to 0 |

One thing caught me out. If you also train the layers called `weight_proj`, their adapters save but don't load back. `train.py` leaves them out.

</details>

## 8. Test it again

```
python ask.py after
```

It asks the same 18 questions with your LoRA switched on, and saves the answers in `after.json`. `<|end_message|>` marks where it decided to stop. Read the answers yourself next to `before.json`. Mine are on [the results page](tests.md).

Keep test questions out of the training file. If the model has already seen the question, you're only testing its memory.

## 9. Fix the data and repeat

**Copy your results somewhere safe first.** Each new run replaces the `lora` folder, `before.json`, `after.json` and `loss.json`.

This is where most of the improvement came from. I never changed the model. I read the wrong answers, worked out what the examples hadn't taught, and changed the examples.

| Run | What went wrong | What I changed for the next run |
|---|---|---|
| 1 | Accepted a return after 41 days | Made the return answers say the rule first, then compare the days, then decide. Added examples on both sides of 30 days. |
| 2 | Re-sent a parcel after 3 days | Did the same for late parcels, with examples on both sides of 7 days |
| 3 | Accepted a hammock that had been used | Nothing yet. There isn't one example about a used item. If you want a first exercise, add some to `make_data.py` and train again. |

The data, answers and training log for every run are in [`fine-tune/results`](fine-tune/results/).

## 10. Use your own data

1. Write your conversations in the same format as `train.jsonl`, one per line. Every one needs at least one `user` message and one `assistant` answer. The `system` line is optional.
2. Take out real names, emails, addresses and order numbers first. A model can repeat what it was trained on.
3. Put 20 or so different questions in `tests.json`, and keep them out of the training file. Each one looks like `{"system": "your rules", "prompt": "the question"}`, with commas between them and square brackets around the whole list. If there are no rules, write `"system": null`.
4. Run these one at a time:

   ```
   python ask.py before
   python train.py --check
   python train.py
   python ask.py after
   ```

**Don't run `make_data.py` with your own data.** It replaces both of your files with my made-up shop.

Answers stop after 120 tokens, which is about 90 words. If yours need to be longer, change `n=120` in `common.py`.

Training is good at teaching a tone of voice, a format or a way of working. Facts that change, such as prices and stock, are better looked up when the question comes in.

## If something goes wrong

| What you see | What to do |
|---|---|
| `CUDA out of memory` | Close anything else using the graphics card and check `nvidia-smi`. If your card has less than about 60 GB, it won't fit. Go back to [step 1](#1-check-your-graphics-card). |
| `No model in ...` | Run the download in step 4 from inside the `fine-tune` folder. If the model is somewhere else, put its folder in front of the command: `MODEL=/path/to/model python train.py` |
| `Unknown quantization type, got modelopt` | You can ignore this one. I saw it on every run. |
| `No module named ...` | Run `source env/bin/activate`, then try again |

## Where llama.cpp fits in

llama.cpp runs a finished model. It didn't do any of the training here. If you want your fine-tune in llama.cpp, the adapter has to be built into the model (that's called merging) and saved as a GGUF file, the type llama.cpp opens. I haven't done that step with this model. [drost-ai's project](https://github.com/drost-ai/finetune-inkling-2-mini) shows it for the finished chat version, Inkling 2 Mini.
