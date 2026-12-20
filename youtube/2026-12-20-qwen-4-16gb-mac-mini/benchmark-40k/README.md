# Golden Four · three-file comparison

See [engines.csv](engines.csv) and [runs.csv](runs.csv) for the raw tables, or [ALL-31-ENGINES.md](../engines/ALL-31-ENGINES.md) for the full breakdown. This snapshot includes 45 verified requests out of 45 planned engine/file pairs. 39 original responses have grading evidence. Each completed cell uses one generation. Rows without an answer have no accuracy score.

## What was held constant

* Qwen4-35B-A3B on the physical Apple M6 Mac mini with 16 GB unified memory. Files 7, 8 and 9 use exactly the same single user message across engines, checked by SHA-256. Temperature zero, maximum 1,408 generated tokens. No model sees an answer from another run.
* The original eight results cover all six Splash and Sushi cells plus InferSSD and QuestWend on file 8. The other 37 cells use a fresh engine process per file. Earlier runs could use warm processes but reported no reused prompt tokens. The prompt and grade are matched. The 25 gaps were two files each for InferSSD and QuestWend, plus three each for llama.cpp, BigMoeOnEdge, Strata, PolyStrata, QVex, oMLX and Basalt. We assigned all three to Magnitude, AirMind, qwen4-metal and NVSpool as well. Hardware, prompts and scoring are fixed, while engines differ in tokenizer, backend, acceleration, cache, supported quantization and warm-up. These are engine and model configurations. A controlled quantization comparison would require keeping the backend and model family settings fixed.
* Input length is measured by the backend. The message hash checks the raw text independent of tokenization. If available the request usage reports the number of reused tokens. AirMind's prefill log confirms this when the usage field is absent. Unknown or nonzero reuse prevents a strict pass.
* The benchmark asks for the exact first three code lines, then a JSON array of 24 records. Each record must match all fields and types at the specified position. The row score can include partial credit for individually readable objects. A file pass requires valid JSON and complete output. The anywhere count helps diagnose displaced records. Scores for the first, middle and last eight records appear in blocks.
* Median generation rate uses the per-engine speed in the run log, preferring a server measurement when available. The separate median_stream_tps column uses the same calculation for visible responses across engines, (output tokens minus one) divided by seconds after first text. First-text latency is measured independently. Hidden reasoning, truncation, unverified input, and missing replies cannot pass. No speed threshold is applied to the time it takes to read the prompt. A file passes if it meets both speed and accuracy requirements.
* The original AirMind pilot trimmed its input. [Excluded attempts](excluded.csv) preserves that failure. qwen4-metal's regular model loader estimated 20,302,528,512 resident GPU bytes, more than the whole 16 GiB machine. With lazy loading the three requests went to the server and were refused before generation at the 14 GiB GPU limit. Those are load failures, with no assigned quality score.

## How to read the accuracy scores

In file 9, the same IQ4_XS model scored 24/24 on Splash and llama.cpp, 21/24 on Magnitude and 16/24 on AirMind. The engine configuration clearly matters. On that file four setups produced byte-identical answers with the same skipped record, including the modified NVSpool, Basalt, oMLX and QVex. Their 15/24 answers contain 23 of the requested 24 records. Moving one position can cause several errors. One run per setup cannot isolate the contributions of quantization, template, cache, runtime, or the model itself.

## Engine settings

Splash used tuned IQ4_XS with DFlash2, NVFP4 KV, BF16 recurrent state and 5800M expert memory. Sushi used STQ with MTP. All files in this comparison used the same numbered retrieval task. These settings differ from the default Splash test and from the app tests.

MLX mixed 4/5 means the 40 expert blocks each used 4-bit gate and up projections with 5-bit down projections. Some other tensors used 8 bits. The original NVSpool exact strategy on shared storage stopped before generating on every file. The model stores 512 values in 80 32-bit words for a down projection, while the engine treated each group as 4-bit. The tests retained the model files used on this Mini.

## Separate NVSpool compatibility run

The original engine read 5-bit down projections as 4-bit and stopped on all three files. A separate local copy used the width specified in the model for each projection. The weights, questions and grading stayed the same. 3/3 files scored. 63/72 records and 9/9 codes. Median 6.35 tok/s. 0/3 full passes. The server did not report reused tokens. The rate alone was below 40 tok/s. See [the separate log](modified.csv) and [the two helper functions](widths.py). This run is outside the 45 original combinations. We changed the projection width in private copies of pooled.py, layermajor.py and sweep.py. The benchmark selected the same expert strategy throughout.

## Replay offline

Run `python3 replay.py` in this directory. No GPU, models, external services or extra packages are needed. It verifies the prompt and answer hashes, then rechecks the row scores, codes and order from the saved responses. It cannot independently measure hardware speed. [All engine results](engines.csv) and [the per-file log](runs.csv) include the precise counts. The [prompt bank](files.json) contains reference values for grading, only its text field was sent to each server.
