# Set up Strata on a 16 GB Mac mini (agent-ready)

This is the exact setup from the video, tested on a 16 GB M-series Mac mini on 2 Dec 2026 with **Strata 0.2.23** (engine 0.1.70, Metal) and **LM Studio 0.4.26**. Strata updates often, so check your version against these.

You can follow it by hand, or point your coding agent (Claude Code, Codex and so on) at this folder and ask it to set up the same thing. Steps that need your password are marked **(you)**: the agent should stop and ask you to run them.

## What you need
- A Mac with Apple Silicon (M1 or newer) on macOS 15 or later. We used 16 GB of memory.
- About **70 GB free on the internal SSD** for the 125B model (66.4 GB of files plus about 1.5 GB Strata adds). External drives aren't supported for streaming.
- About 9 GB more if you also want the small model.

## 1. Install Strata
1. Download the file ending in `macOS-arm64.dmg` from https://github.com/Niko1221/Strata/releases (about 160 MB, signed by Apple).
2. Drag Strata to Applications and open it.
3. The command line tool ships inside the app:
   ```bash
   STRATA=/Applications/Strata.app/Contents/Resources/control/bin/strata
   ```

On a Mac, Strata runs only three model families: **Qwen3.8-Flash-Next** (125B), **Hy4-Flash** (220B) and **Inkling-2-Mini** (26B). Other models won't open.

## 2. Check before you download (downloads nothing)
```bash
$STRATA launch --plan --family qwen --model q2_0
```
On 16 GB it says the model doesn't fit in memory and its experts will be read from the SSD. It doesn't refuse.

## 3. The 125B model: Qwen3.8-Flash-Next Q2_0
Let Strata download and set it up, and save it as a preset the app also sees:
```bash
$STRATA launch --family qwen --model q2_0 --context 8k --vision off --drafting off --save-preset "Qwen 125B (SSD streaming)"
```
If you already have the Q2_0 files, point at their folder instead:
```bash
$STRATA launch --model-path PATH_TO_YOUR_Q2_0_FOLDER --model q2_0 --context 8k --vision off --drafting off --save-preset "Qwen 125B (SSD streaming)"
```
At default settings Strata keeps about 0.8 GB of experts in memory on a 16 GB Mac and streams the rest from the SSD: about **5 tokens a second**.

## 4. Make the 125B faster: more experts in memory
Do step 3 first: it creates the 125B's run config that this edits. Strata calls the memory that holds experts the **arena**. The app has no setting for it, but each model's run config takes environment flags. [`arena-toggle.py`](arena-toggle.py) sets `STRATA_METAL_ARENA_GB` in the 125B's run config:
```bash
python3 arena-toggle.py 6        # 6 GB of experts in memory: about 10-11 tokens a second
python3 arena-toggle.py 4        # 4 GB: about 8-9 tokens a second
python3 arena-toggle.py default  # back to Strata's own pick
```
Then stop and start the model again (in the app, or `$STRATA launch --stop` then `$STRATA launch --preset "Qwen 125B (SSD streaming)"`). Strata's log shows the new size as `expert arena 6.00 GB`.

We stopped at 6 GB. At 6 GB the Mac still had about a quarter of its memory free; going higher on 16 GB risks freezing the Mac. `STRATA_METAL_KEEP_FREE_GB` did not grow the arena for us; only `STRATA_METAL_ARENA_GB` did.

## 5. The small model: Inkling-2-Mini UD-Q2_K_XL (same file in both apps)
1. Download `Inkling-2-Mini-UD-Q2_K_XL.gguf` (9.14 GB) from https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
2. **(you) Raise the graphics memory limit first.** Strata converts this 9 GB file into almost 12 GB in memory, and a 16 GB Mac only gives the graphics side about 12 GB by default, so at normal settings it crashes with "Insufficient Memory". This lets it use 14 GB and resets when you restart:
   ```bash
   sudo sysctl iogpu.wired_limit_mb=14336
   ```
   Check it with `sysctl iogpu.wired_limit_mb` (0 means the default). Run it again after every restart, before you start this model. It leaves very little free memory, and macOS swaps (about 5 GB in our test).
3. Add it to Strata:
   ```bash
   $STRATA launch --model-path PATH_TO/Inkling-2-Mini-UD-Q2_K_XL.gguf --custom-label Inkling-2-Mini --context 8k --vision off --drafting off --save-preset "Inkling 2 Mini"
   ```
   Strata lists it as a custom build of Inkling-2-Mini (its own download list doesn't offer this size).
4. LM Studio: update its llama.cpp engine first (we needed 2.84.0; 2.55.0 can't load the `inkling2_loop` architecture). In a terminal: `lms runtime update -y` (`lms` works once LM Studio has been opened at least once). Then load the same file.

Run one app's model at a time on 16 GB.

## 6. Measure your own speed
[`bench.py`](bench.py) asks two fixed prompts through any OpenAI-compatible server and prints the median first-word time and tokens a second:
```bash
python3 bench.py http://127.0.0.1:8080 qwen3.8-flash-next-q2_0 "125B default" 3
```
The arguments are: the server address, the model name, a label for your own notes, and how many runs. Get the model name from the server with `curl http://127.0.0.1:8080/v1/models`.
Strata serves on port 8080 here; LM Studio's server is usually http://127.0.0.1:1234 (use its model name). Our numbers are in [tests.md](../tests.md). Post yours (memory size and tokens a second) in the video comments.

## Preset files
[`qwen-125b-ssd-streaming.json`](qwen-125b-ssd-streaming.json) and [`inkling-2-mini.json`](inkling-2-mini.json) are the presets as Strata saved them, with our paths replaced by placeholders. You don't need to copy them; `--save-preset` above makes the same thing. They live in `~/.config/strata/launch-presets/`.
