# Mosskeep on the 16 GB M6 Mac mini

[All measurements and prompts](results.csv) · [Back to main folder](../README.md) · [Splash Deep Dive](../SPLASH-DEEP-DIVE.md)

One Qwen4-35B-A3B IQ4_XS conversation in Splash 1.8.2. The model wrote every version of the standalone HTML game. I specified the edits, tested the game and reported problems. I made no manual repairs to its game code.

## Last edit

Qwen started with **83,352 input tokens**, wrote 8,665 more and ended at 92,017. It started writing in 10.7 seconds, generated at **23.27 tokens/s** and took 6m 23s to return the full page. The median across the 12 builds was 25.41 tokens/s. 0 of 12 reached 40 tokens/s.

- With towers and upgrades I cleared all 5 waves with 50 kills and 10 lives left. [Wave 4 screenshot](captures/v12.campaign-wave4.png)
- With no towers, the game ended in wave 2 with 0 lives.
- At 2×, a raider travelled 2.00 times as far over the same interval.
- First-message test. I defined “light the beacons” once at the start, then asked for it by name in the last edit. Qwen got all three details right. Pressing B put a pulsing gold halo on both towers and showed “Beacons on”. Pressing it again reversed both effects. The first draft included an unused beacons flag. Versions 2 through 11 contained no such reference. The last prompt pointed back to the first message without restating the details. [On](captures/v12-on.png) · [Off](captures/v12-off.png)

## What changed during play

The first version won with six lives left. The controls initially covered some of the text. Qwen cleaned up the top bar and removed the obstructed tooltip by v04. The new upgrades in v05 let the test player finish with ten lives. In v06 Qwen fixed an arrow-targeting bug I pointed out. An arrow tracked a list position that could refer to the next raider after a kill. The corrected code follows a specific raider and drops shots whose target is gone.

With zero cached input on v09, time to first text was 51.6 seconds. With 66,208 cached tokens on v10 it was 3.2 seconds. Both answers generated at about 25 tokens/s. A connection interruption between v08 and v09 delayed collection. No prompts or replies were skipped. The Mini recorded a clean exit after v12.

## Build log

Input includes the entire preceding conversation and the current request. Cached input is part of that count. Speed measures output after the first text. Total time is for that request, excluding the gap between edits.

| Build | Change | Input | Cached | Output | Tokens/s | First text | Total | Play | Campaign |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| v01 | [Initial game](captures/v01-battle.png) | 532 | 0 | 5,759 | 29.94 | 3.6 s | 3m 16s | Pass | Pass |
| v02 | Fast-forward | 6,460 | 512 | 5,919 | 24.64 | 4.7 s | 4m 05s | Pass | Pass |
| v03 | Mushroom knights | 12,481 | 12,352 | 6,525 | 28.37 | 3.3 s | 3m 53s | Pass | — |
| v04 | HUD and range preview | 19,153 | 18,976 | 6,774 | 25.33 | 3.3 s | 4m 31s | Pass | — |
| v05 | Tower upgrades | 26,035 | 25,920 | 7,262 | 23.23 | 3.1 s | 5m 16s | Pass | Pass |
| v06 | Arrow targeting and hit effects | 33,410 | 26,016 | 7,526 | 26.65 | 5.7 s | 4m 48s | Pass | — |
| v07 | Keep artwork | 41,032 | 33,376 | 8,730 | 26.14 | 5.8 s | 5m 40s | Pass | — |
| v08 | Wave briefing | 49,894 | 41,024 | 8,009 | 25.43 | 9.9 s | 5m 25s | Pass | — |
| v09 | Tower art | 58,009 | 0 | 8,225 | 24.83 | 51.5 s | 6m 23s | Pass | — |
| v10 | Keyboard shortcuts | 66,328 | 66,208 | 8,323 | 25.39 | 3.2 s | 5m 31s | Pass | Pass |
| v11 | Trail markers | 74,760 | 66,304 | 8,519 | 25.99 | 10.1 s | 5m 38s | Pass | — |
| v12 | [Recall first instruction](captures/v12-on.png) | 83,352 | 74,752 | 8,665 | 23.27 | 10.7 s | 6m 23s | Pass | Pass |

## What the checks cover

Offline Chromium ran each page using mouse clicks and read-only game snapshots. Basic play included buying towers, trying to overspend, starting a wave, enemy movement, pause, resume, a kill, its reward, restart, and the speed switch from v02. Campaign checks used a controlled browser clock, played both defended and undefended games, and tested upgrades and shortcuts as they appeared. A dash means no campaign run on that version. The final controls were also tried in real time.

The identical prior prompts and replies were verified on every turn. No filler, summary or separate code editor was used. Each answer repeats the game source, so recent code also carries forward most past decisions. Only one game and one conversation were tested. Success on these checks does not establish general accuracy at this length.

## Configuration

DFlash2, 5,400 MiB expert memory, 64 MiB lookup-table cache, NVFP4 KV cache, BF16 recurrent state, 102,400-token capacity, temperature zero, thinking and disk prompt caching off. Splash launch settings matched the [earlier 100K retrieval runs](../benchmark-100k/three-runs.md) apart from the port. That test reached 43.36 tokens/s median on three fresh 100,000-token inputs with short structured answers.
