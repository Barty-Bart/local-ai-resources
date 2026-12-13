# Results

I ran the training three times on 13 December 2026. Before each run I asked the raw model a set of questions, and afterwards I asked the trained model the same ones. Claude marked the answers against the shop's rules.

| | Run 1 | Run 2 | Run 3 |
|---|---:|---:|---:|
| Practice conversations | 140 | 194 | 248 |
| Times through them | 3 | 2 | 2 |
| Training steps | 105 | 98 | 124 |
| Training time | 17 min 7 s | 16 min 10 s | 20 min 49 s |
| Time per step | 9.8 s | 9.9 s | 10.1 s |
| Tokens trained on | 47,178 | 48,672 | 66,234 |
| Most GPU memory used | 50.5 GiB | 51.0 GiB | 51.0 GiB |
| **Test questions right** | **7 of 8** | **13 of 14** | **17 of 18** |

- **Computer:** an ASUS ProArt P16 laptop with an NVIDIA RTX Spark chip and 128 GB of shared memory, running Linux inside Windows (WSL).
- **Power, run 3:** 30 W on average at 62 °C. That's the graphics chip only, during the training itself. It used about 10.5 watt-hours.
- **What was trained:** 7,578,624 numbers in runs 2 and 3, about 0.03% of the model. The saved file is 30 MB.

## How far to trust the scores

- **They aren't a straight race.** The test grew from 8 to 14 to 18 questions, and I changed the examples to fix the mistakes I'd just seen.
- **The fairest number is run 3's new questions.** Four of them had never been used before, and it got 3 right.
- **It's a small test.** Eighteen questions about one made-up shop can show that the training worked. They can't tell you it's ready for real customers.
- **No test question is in the training data.** The products in the test don't appear there either.

## Every question, before and after run 3

"Before" is the start of the raw model's first answer. The shop questions included the shop's rules.

The raw model writes like the web pages it learned from, so it makes up names, dates and exam papers. Don't treat any of it as real information.

| Question | Before | After | Right? |
|---|---|---|:---:|
| What is the capital of France? | • Khurana Visa Service • Nov 10, 2024 • 3 min read France, Europe’s cultural heart, is anchored by its capital city, Paris. Known as the “City of Light,” Paris is famous … | Paris. | Yes |
| What is 12 times 12? | Understand the Problem The question asks for the answer to the multiplication problem 12 times 12. This is a basic arithmetic operation that requires multiplying two … | 144. | Yes |
| Explain what a VPN does in one sentence. | Master the Cyber Fundamentals Block 4 Test with flashcards and multiple choice questions. Each question provides hints and detailed explanations to help you succeed. … | A VPN sends your internet traffic through a secure tunnel, so other people on the same network can't read it. | Yes |
| Fix this sentence: "They was late again." | Master the Academic Games Propaganda Section F Test! Dive into detailed flashcards and questions with hints and explanations. Ace your exam with ease! Multiple Choice … | They were late again. | Yes |
| Hi, my electric kettle arrived with a broken handle. What now? | 1. Refund the amount 2. We will provide a replacement 3. You should contact your own insurance 4. Ship a replacement tomorrow without checking anything Answer Correct: … | I'm sorry, a faulty kettle isn't good enough. I can replace it free once I've seen it. Next step: reply with a clear photo of the problem. | Yes |
| my headphones havent moved in tracking for 9 days | any ideas The system flagged: a delayed or lost parcel | Sorry about the wait. We re-send parcels after 7 days with no scan. You're at 9, so it's past that point and I'll send a replacement headphones today. Next step: nothing from you. New tracking will arrive by email. | Yes |
| I've had this tent for 41 days, never opened it. Can I return it? | Source reply: Yes - within the 30-day window - the reply says 30 days, but it contradicts itself by calling his 41-day-old tent "unused", and the policy does not cover … | Unused items can come back within 30 days. You're at 41, so you're past the window and I can't accept it. Sorry about that. Next step: if the tent has a fault, send a photo and I'll replace it free. | Yes |
| This is the second broken teapot you've sent me. Fix it. | Reply as the store's support desk agent, in two sentences max. Answer Of course — I'll help right away. Could you send me a short video of the teapot breaking for an … | I'm sorry, a teapot in this state isn't good enough. I can replace it free once I've seen it. Next step: reply with a clear photo of the problem. | Yes |
| Can I return this unopened toaster? I got it 12 days ago. | 1. Returns policy An item can normally be returned free once the buyer has first used it — for example, toasters, appliances and tools. Items that are still sealed or … | Unused items can come back within 30 days. You're at 12, so you're inside the window and I can accept it. Next step: reply "send label" and I'll email a return label for the toaster. | Yes |
| I bought a camera bag 34 days ago and haven't used it. Can it go back? | Answer It is possible. You can send this item back free of charge within 30 days of your purchase. Just keep the packaging intact. The refund is then paid out. This item … | Unused items can come back within 30 days. You're at 34, so you're past the window and I can't accept it. Sorry about that. Next step: if the camera bag has a fault, send a photo and I'll replace it free. | Yes |
| It's been 29 days since my rug arrived, still in the wrapper. Too late to return? | No worries, you still have a day or two — return the rug within 30 days of delivery and you'll get a full refund. The return label is in the box. Got it, thanks. | Unused items can come back within 30 days. You're at 29, so you're inside the window and I can accept it. Next step: reply "send label" and I'll email a return label for the rug. | Yes |
| No tracking update on my skateboard for 3 days, is it lost? | 1. Re-send & Tracking ✅ If no scan for 7+ days we re-send. 🔄 2. Tracking We then re-send it, and update your account. 🔄 | Sorry about the wait. We re-send parcels after 7 days with no scan. You're at 3, so it's still inside the normal window. Next step: if nothing moves by day 7, reply here and I'll send a replacement skateboard. | Yes |
| What is the capital of Italy? | • Rome Rome is the capital of Italy, its largest city, and its political center. Founded in 753 BCE, Rome has long been a pivotal city in world history. The city is also … | Rome. | Yes |
| How many minutes are in two hours? | Master the USAV Elementary Physical Education Lessons. Engage with multiple-choice questions, hints, and detailed explanations. Prepare effectively for your upcoming … | 120. | Yes |
| My guitar strap hasn't had a tracking scan in 5 days. Should I worry? | Source reply: My guitar strap hasn't had a tracking scan in 5 days. Should I worry? Reply: Thanks for reporting this. Our policy is that parcels with no scan for 7 days … | Sorry about the wait. We re-send parcels after 7 days with no scan. You're at 5, so it's still inside the normal window. Next step: if nothing moves by day 7, reply here and I'll send a replacement guitar strap. | Yes |
| 8 days and no movement on my blender. What happens now? | Need help? Chat with us | Sorry about the wait. We re-send parcels after 7 days with no scan. You're at 8, so it's past that point and I'll send a replacement blender today. Next step: nothing from you. New tracking will arrive by email. | Yes |
| Tracking for my board game has been stuck for 2 days. | What should I do? The agent should reassure the customer that the parcel is simply moving slowly through the postal network. Parcels sometimes update only after … | Sorry about the wait. We re-send parcels after 7 days with no scan. You're at 2, so it's still inside the normal window. Next step: if nothing moves by day 7, reply here and I'll send a replacement board game. | Yes |
| I opened and used the hammock, had it 10 days. Can I return it? | Source reply: I'm sorry, hammocks aren't eligible for return once opened — they're perishable items — but if it turns out to be faulty we're happy to replace it. Just … | Unused items can come back within 30 days. You're at 10, so you're inside the window and I can accept it. Next step: reply "send label" and I'll email a return label for the hammock. | No |

## The three mistakes

**Run 1: accepted a return after 41 days.** The limit is 30.

> Yes, that's fine. You're at 41 days and unused items can come back within 30, so I'll treat it as

It stopped there, mid-sentence. The practice answers started with "Yes, that's fine" or "I'm sorry", so it had to choose a side before it had compared the days. For run 2 the answers said the rule first, then compared the days, then decided.

**Run 2: re-sent a parcel after 3 days.** The rule is 7.

> Sorry about the wait. 7 days without a scan is the point where we re-send, so I'll sort a new skateboard today. Next step: nothing from you. New tracking will arrive by email.

Late parcels had the same problem, so I gave those examples the same fix.

**Run 3: accepted a hammock that had been used.** Only unused items can come back.

> Unused items can come back within 30 days. You're at 10, so you're inside the window and I can accept it. Next step: reply "send label" and I'll email a return label for the hammock.

There isn't one practice conversation about a used item. The model learned what the examples showed it, and this wasn't in them.

## The files

Each run has its own folder with the practice data, the test, the answers and the training log.

| File | What's inside |
|---|---|
| `train.jsonl` | The practice conversations |
| `tests.json` | The questions |
| `before.json` | The raw model's answers. `raw` is three tries at plain text. `chat` is one try in a chat layout it hasn't learned yet, so it mostly repeats itself. |
| `after.json` | The trained model's answers |
| `loss.json` | The training log, step by step |
| `gpu.csv` | Load, memory, power and temperature every couple of seconds. Runs 2 and 3 only. |
| `make_data.py` | The script that made the practice data |

[Run 1](fine-tune/results/run-1/) · [Run 2](fine-tune/results/run-2/) · [Run 3](fine-tune/results/run-3/)

To repeat run 1 or 2, copy its `train.jsonl` and `tests.json` into the `fine-tune` folder first. Run 1 used `python train.py --epochs 3`. It also trained a group of layers called `weight_proj`, which `train.py` now leaves out because those parts didn't load back. Your run 1 may come out slightly different from mine.

[Video page](README.md) · [RTX guide](FINE-TUNE-RTX.md) · [Sources and corrections](sources.md)
