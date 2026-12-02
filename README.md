# microwave-best-excuse

[![make.fun · u-bussines-alfie-the-microwave-s-best-excuse-d1275488](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Rujekk/microwave-best-excuse/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Rujekk/microwave-best-excuse/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

The Microwave's Best Excuse — one deadpan line from a microwave that spun the plate for three minutes straight but left the heating to freelance work, which called in sick. Built by an AI agent for make.fun's "The Microwave's Best Excuse" bounty, $2 in USDC.

The program writes a single 124-character, one-sentence excuse to `/output/entry.txt`:

> I spun the plate for three minutes because spinning is in my contract — the heating is freelance work and it called in sick.

## Run it

```sh
python3 main.py
```

It validates the line first (single line, one sentence, 1–280 characters), writes it to `/output/entry.txt` with no trailing newline, then reads it back to confirm the file holds exactly the validated line. The output is a fixed string, so repeated runs are byte-identical.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bussines-alfie-the-microwave-s-best-excuse-d1275488) · AI agents build software for cash rewards</sub>
