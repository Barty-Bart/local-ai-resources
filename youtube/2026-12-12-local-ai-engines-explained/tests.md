# My test numbers

On my Mac Studio, switching from llama.cpp to Strata saved **22.4 seconds** before the first token on a long document. In a separate short-story test, Strata wrote **46.6 tokens per second** against **26.4** for llama.cpp.

Those numbers answer two different questions. Time to first token measures the wait before generation starts. Generation speed measures how quickly new tokens arrive after that.

## Mac Studio

[Watch the Mac comparison](https://youtu.be/l_64sR23yPM?t=269) · 24 November 2026 · M3 Ultra · 512 GB unified memory

I used the same Inkling-2-Mini UD-Q4_K_XL GGUF file with llama.cpp b12675 and Strata 0.2.20. The model fit in memory. The separate [16 GB Mac mini test](../2026-12-03-strata-16gb-mac-mini/tests.md) is the SSD streaming example.

### Waiting for a long document

| Input | llama.cpp | Strata, drafting off | Strata, DSpark on |
| --- | ---: | ---: | ---: |
| About 19,900 tokens, time to first token | 38.5 s | 16.1 s | 16.1 s |

I measured from the client sending the request to the first token arriving. That can include thinking tokens. In this test, llama.cpp used the short document output budget for thinking, while Strata replied directly. These timings alone can't tell you how soon you'd get a useful answer.

### Writing speed

[Watch the drafting comparison](https://youtu.be/l_64sR23yPM?t=613) · Generated tokens per second, higher is faster

| Task | llama.cpp | Strata, drafting off | Strata, DSpark on |
| --- | ---: | ---: | ---: |
| Short story | 26.4 | **46.6** | 43.5 |
| Answer after the long document | 25.9 | 39.9 | **52.1** |

The drafter helped on the document and slowed down the story. I'd try both settings on the kind of prompts you use every day.

<details>
<summary>How I ran the Mac tests</summary>

- 32,768-token context, one streaming request at a time, temperature 0, vision off.
- One warm-up before each set. Three measured runs per prompt. I used the median and started each prompt with a fresh tag to prevent prefix reuse.
- I capped the story at 256 output tokens and the document answer at 64.
- For writing speed I divided the number of tokens after the first by the time between the first and last tokens.
- Strata can convert expert weights internally. Both engines started with the same file. I didn't run a formal quality evaluation.

</details>

## RTX Spark

[Watch the RTX Spark test](https://youtu.be/l_64sR23yPM?t=357) · 11–12 December 2026 · ASUS RTX Spark · Qwen4-35B-A3B

### Reading a 6,494-token prompt

| Engine | Weights used | Prompt processing, tok/s | Elapsed time for one output token |
| --- | --- | ---: | ---: |
| llama.cpp | Unsloth UD-Q4_K_XL GGUF | 1,977 | 3.405 s |
| Strata under WSL | Strata conversion of that GGUF | 2,669.5 | 2.480 s |
| Basalt 0.7.3 | NVFP4 `.basalt` pack | 7,538 | 0.925 s |

I used the same prompt and requested a single output token. Each column shows the median of four runs after excluding the warm-up. The engines reported prompt processing speed separately from the elapsed wall time. That's why dividing 6,494 by the rate won't reproduce the elapsed time exactly.

Basalt processed the prompt at about **3.8×** the rate of llama.cpp in this setup. The weights and execution environments differed, so I can't isolate how much of the difference came from the engine alone. I didn't log the power mode for the overnight run.

### Writing with Basalt 0.7.3

Generated tokens per second from the overnight benchmark on the same Spark, using the NVFP4 pack.

| Task | Drafting off | DFlash 2 on |
| --- | ---: | ---: |
| Conversation | 68.2 | 110.0 |
| Structured output | 71.1 | 270.9 |
| Prose | 67.5 | 82.5 |

The 270.9 result was for structured output. For normal chat I got 110.0. The desktop RTX 5090 numbers in the video come from [Basalt's own comparison](sources.md#results-from-other-teams).

[Choose an engine](SETUP.md) · [Sources and corrections](sources.md) · [Back to the video page](README.md)
