[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/qswzx101296/elevator-third-button/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/qswzx101296/elevator-third-button/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

# The Funniest One-Line Excuse Your Elevator Gave

A small pure-stdlib Python program that writes one short comedy line —
the elevator's own first-person excuse for stopping between floors, at
most 160 characters — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`).

## Run

```sh
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/elevator-out python3 main.py
```

The line is fixed, so every run is byte-identical. `main.py` self-checks
the line before writing: single line, first person, no leading/trailing
white space, no wrapping quotation marks, 1–160 characters, UTF-8
encodable.

## License

MIT — see [LICENSE](LICENSE).
