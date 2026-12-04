# Set up Strata on a 16 GB Mac mini

This is the exact setup from the video. Follow it by hand, or point your agent (Claude, Codex, a local model) at this folder (the scripts are in [`configs/`](configs/)) and say: *"set this up for me"*.

> 🔒 Steps marked **(you)** need your password. An agent should stop and ask you to run those.

## The steps

👉 **[What you need](#what-you-need)**: a Mac and about 68 GB of free space

👉 **[1. Install Strata](#1-install-strata)**: free download, 2 minutes

👉 **[2. Check before you download](#2-check-before-you-download)**: one command, downloads nothing

👉 **[3. Get the big model (125B)](#3-get-the-big-model-125b)**: about 5 tokens a second out of the box

👉 **[4. Make it faster with the arena script](#4-make-it-faster-with-the-arena-script)**: about 10 to 11.5 tokens a second ⚡

👉 **[5. The small model (optional)](#5-the-small-model-optional)**: the Strata vs LM Studio race

👉 **[6. Use it in your other apps](#6-use-it-in-your-other-apps)**: the local server address

👉 **[7. Test your own speed](#7-test-your-own-speed)**: then tell me your numbers in the comments

Run the commands from this folder (the one with this guide in it).

---

## What you need
- A Mac with Apple Silicon (M1 or newer), macOS 15 or later. I used a **16 GB** Mac mini.
- About **68 GB free on the Mac's internal SSD**: the 66.4 GB model (two files) plus about 1.5 GB Strata builds the first time. An external drive won't work: Strata only streams from the internal SSD.
- About 9 GB more if you also want the small model (step 5).

Tested on 2 Dec 2026 with **Strata 0.2.23** (engine 0.1.70, Metal) and **LM Studio 0.4.26**. Strata updates a lot (79 releases between 24 Sep and 3 Dec 2026; the newest on 3 Dec was 0.2.25), so check your version and keep it updated.

---

## 1. Install Strata
- Download the file ending in `macos-arm64.dmg` from **https://github.com/Niko1221/Strata/releases** (about 160 MB; the developer signs it and has Apple notarise it).
- Drag Strata into Applications and open it.
- The terminal tool ships inside the app. Paste this into Terminal so the commands below work:
```bash
STRATA=/Applications/Strata.app/Contents/Resources/control/bin/strata
```

> On a Mac, Strata only runs three models: **Qwen3.8-Flash-Next** (125B), **Hy4-Flash** (220B) and **Inkling-2-Mini** (26B). Other models won't open.

---

## 2. Check before you download
- Paste this. It downloads nothing; it just tells you if the model will fit:
```bash
$STRATA launch --plan --family qwen --model q2_0
```
On 16 GB it says the model doesn't fit in memory and its experts will be read from the SSD. That's fine: it doesn't refuse.

---

## 3. Get the big model (125B)
The model is **Qwen3.8-Flash-Next Q2_0**.

- Paste this. Strata downloads it, sets it up and saves it as a preset the app can see too:
```bash
$STRATA launch --family qwen --model q2_0 --context 8k --vision off --drafting off --save-preset "Qwen 125B (SSD streaming)"
```

- Already have the Q2_0 files? Point at their folder instead:
```bash
$STRATA launch --model-path PATH_TO_YOUR_Q2_0_FOLDER --model q2_0 --context 8k --vision off --drafting off --save-preset "Qwen 125B (SSD streaming)"
```

**What you'll get:** about **5 tokens a second**. On a 16 GB Mac, Strata only keeps about 0.8 GB of experts in memory (it leaves about 7 GB free for macOS on purpose) and reads the rest off the SSD, about 0.7 GB for every token. Step 4 fixes that.

---

## 4. Make it faster with the arena script
Strata keeps experts in a space in memory it calls the **arena**. A bigger arena means fewer trips to the SSD. The app has no button for it, so [`arena-toggle.py`](configs/arena-toggle.py) changes it in the 125B's settings file (it saves a backup first).

- Do step 3 first: it creates the file this script changes.
- Pick a size and paste it:
```bash
python3 configs/arena-toggle.py 6        # 6 GB: about 10-11.5 tokens a second  ← what I used
python3 configs/arena-toggle.py 4        # 4 GB: about 8-9 tokens a second
python3 configs/arena-toggle.py default  # back to Strata's own pick
```

- Restart the model: in the app, or with these two commands:
```bash
$STRATA launch --stop
$STRATA launch --preset "Qwen 125B (SSD streaming)"
```
Strata's log should now say `expert arena 6.00 GB`.

> ⚠️ I stopped at 6 GB on purpose. At 6 GB the Mac still had about a quarter of its memory free; going higher on 16 GB can freeze the Mac. With more memory (24 or 32 GB) you can go bigger.
>
> `STRATA_METAL_KEEP_FREE_GB` didn't grow the arena for me. Only `STRATA_METAL_ARENA_GB` (what the script sets) did.

---

## 5. The small model (optional)
This is the race from the video: the same **Inkling-2-Mini UD-Q2_K_XL** file in Strata and in LM Studio.

- Download `Inkling-2-Mini-UD-Q2_K_XL.gguf` (9.14 GB) from **https://huggingface.co/unsloth/Inkling-2-Mini-GGUF**
- **(you)** Raise the graphics memory limit to 14 GB:
```bash
sudo sysctl iogpu.wired_limit_mb=14336
```
> Why: Strata turns this 9 GB file into almost 12 GB in memory, and a 16 GB Mac only gives the graphics side about 12 GB by default, so without this it crashes with "Insufficient Memory".
>
> ⚠️ Close your other apps first. With the limit raised there's very little memory left (about 5 GB went to swap in my test) and the Mac can stop responding. A restart puts the default back, so run it again after every restart. `sysctl iogpu.wired_limit_mb` shows the current value (0 = default).

- Add it to Strata:
```bash
$STRATA launch --model-path PATH_TO/Inkling-2-Mini-UD-Q2_K_XL.gguf --custom-label Inkling-2-Mini --context 8k --vision off --drafting off --save-preset "Inkling 2 Mini"
```
Strata lists it as a custom build of Inkling-2-Mini (its own download list doesn't offer this size).

- For LM Studio, update its llama.cpp engine first (I needed 2.84.0; 2.55.0 can't load the `inkling2_loop` architecture). In Terminal: `lms runtime update -y` (`lms` works once you've opened LM Studio at least once). Then load the same file.

> On 16 GB, run one app's model at a time.

---

## 6. Use it in your other apps
- In the Strata app, open **More → Serving**. Strata runs a local server, just like LM Studio does.
- Copy the **API base URL**. Mine was:
```
http://127.0.0.1:47831/v1
```
That's the address used everywhere in this guide. If yours is different, use yours.

- Paste it into any tool that takes an OpenAI-compatible base URL. It speaks the OpenAI API format, so for example a [Hermes agent](https://github.com/NousResearch/hermes-agent) can use the 125B (not tested here).
- Check the server is up and see which model is loaded:
```bash
curl http://127.0.0.1:47831/v1/models
```

---

## 7. Test your own speed
[`bench.py`](configs/bench.py) asks two fixed questions and prints the time to the first word and the tokens a second.

- Paste this (server address, model name, a label for your notes, how many runs):
```bash
python3 configs/bench.py http://127.0.0.1:47831 qwen3.8-flash-next-q2_0 "125B default" 3
```
Get the model name from `curl http://127.0.0.1:47831/v1/models`. To test LM Studio, use its server instead (usually `http://127.0.0.1:1234`) and its model name.

- Compare with **[my numbers](tests.md)**.
- **Tell me in the video comments:** how much memory your Mac has and how many tokens a second you got.

---

## The preset files
[`qwen-125b-ssd-streaming.json`](configs/qwen-125b-ssd-streaming.json) and [`inkling-2-mini.json`](configs/inkling-2-mini.json) are my presets as Strata saved them, with my paths swapped for placeholders and the port set to 47831 (the Serving page address). You don't need them: `--save-preset` above makes the same thing. Strata keeps them in `~/.config/strata/launch-presets/`.
