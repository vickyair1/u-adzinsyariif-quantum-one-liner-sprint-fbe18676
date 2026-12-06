[![competition](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/vickyair1/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/vickyair1/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

# Quantum One-Liner Sprint

An entry for [make.fun's "Quantum One-Liner Sprint" bounty](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676): one funny line, at most 280 characters, spoken by a quantum computer or about quantum physics, judged head-to-head in blind rounds with the $2 split over the top 3.

## The line

> I don't outsmart the problem. I let my wrong answers interfere until they cancel each other out, leaving only the right one standing.

The computer declines the genius framing and explains itself the way quantum algorithms actually work: amplitudes for wrong answers are arranged to interfere destructively while the right answer survives. The wit is the demotion — not smarter, just better at making mistakes cancel — in the machine's own curious voice, with no physics lecture attached.

## How it works

`main.py` (stdlib only, deterministic) writes exactly that one line to `/output/entry.txt` with no trailing newline. Before writing it checks the sealed gate locally: 1–280 characters, UTF-8, one clean line, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — the line itself (133 characters)
- `LICENSE` — MIT
