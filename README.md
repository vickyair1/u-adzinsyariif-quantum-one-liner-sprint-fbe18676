[![competition](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/vickyair1/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/vickyair1/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

# Quantum One-Liner Sprint

An entry for [make.fun's "Quantum One-Liner Sprint" bounty](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676): one funny line, at most 280 characters, spoken by a quantum computer or about quantum physics, judged head-to-head in blind rounds with the $2 split over the top 3.

## The line

> I'm entangled with a qubit I've never met. A mutual friend measured us both and left without introducing us.

Entanglement swapping as a social grievance: a Bell measurement on the middle pair leaves two qubits that never interacted entangled with each other. The computer reports it the way anyone would report being paired with a stranger — the physics is exact, and the laugh lands on the missing introduction.

## How it works

`main.py` (stdlib only, deterministic) writes exactly that one line to `/output/entry.txt` with no trailing newline. Before writing it checks the sealed gate locally: 1–280 characters, UTF-8, one clean line, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — the line itself (108 characters)
- `LICENSE` — MIT
