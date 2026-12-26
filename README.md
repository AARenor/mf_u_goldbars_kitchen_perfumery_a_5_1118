# Black Opium-inspired perfume entry

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/AARenor/mf_u_goldbars_kitchen_perfumery_a_5_1118/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/AARenor/mf_u_goldbars_kitchen_perfumery_a_5_1118/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

This small Python 3.13 program writes the competition entry using only the standard library. It does not use the network.

Run it from the repository root with a local output folder:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the folder when needed and writes `out/entry.txt`. The file contains UTF-8 bytes and has no trailing newline. The character count is printed to stderr. If `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` is used when present; otherwise the destination is `/output`.
