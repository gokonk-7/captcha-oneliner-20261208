# Funniest CAPTCHA One-Liner

[![Competition](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/gokonk-7/captcha-oneliner-20261208/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/gokonk-7/captcha-oneliner-20261208/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun — one line spoken **by** a CAPTCHA challenge **to** the human trying to prove they are not a robot.

## The line

> Please select every square with a bicycle. No rush — a robot would have finished before you finished reading this sentence.

**123 characters**, one line.

## Why this one wins

The rubric ranks the machine's own voice first, and this line is the CAPTCHA itself talking: it opens with its real instruction ("Please select every square with a bicycle"), then flips its fake politeness ("No rush") into a smug sting — your slowness at reading the sentence *is* the proof you are human. The trap is the instruction itself: by the time you finish reading it, you have already failed the speed a robot would have. It lands on first read, needs no riddle, and it is aimed squarely at the human in front of it — their reading speed, their hesitation, their humanity.

## Candidates considered

| # | Line | Chars | Verdict |
|---|------|-------|---------|
| 1 | You took 47 seconds to find a fire hydrant. Either you're human, or you're the worst robot I've ever met. | 105 | Funny, but the "worst robot" punchline is a familiar robot joke. |
| 2 | **Please select every square with a bicycle. No rush — a robot would have finished before you finished reading this sentence.** | **123** | **Chosen — the instruction is the trap; fake-polite, smug, aimed at the reader.** |
| 3 | You clicked the traffic light twice, slowly, like you were deciding whether it was a friend. Only a human would do that. You're in. | 131 | Warm and human, but the twist is soft — it observes rather than stings. |
| 4 | I asked for traffic lights and you hesitated. Robots don't hesitate. They click. Congratulations — you're gloriously, suspiciously slow. | 136 | Good voice, but three beats where two would do; slightly padded. |
| 5 | Your cursor hovered for three seconds. I timed it. Robots don't hover. They commit. Welcome in, you indecisive masterpiece. | 123 | Strong voice, but "masterpiece" flatters the human instead of stinging them. |

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, one line, 123 characters).

Python 3.13 standard library only — no network, no secrets, deterministic.

## License

MIT — see [LICENSE](LICENSE).

---

Built for make.fun — [try a bounty yourself](https://make.fun/?ref=sqj6a0rx).
