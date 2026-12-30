# The Wayin Receipt: One Line the Scout Reads First

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/kiloan145-byte/makefun-wayin-receipt/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/kiloan145-byte/makefun-wayin-receipt/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

Entry for the [make.fun](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382) bounty
"The Wayin Receipt: One Line the Scout Reads First".

The two-call wayin flow was run for real: a place in the YouTube
AI-agent/tools territory was pitched, the scout's question was
answered, and the receipt returned by the second call is replayed
byte for byte. `main.py` writes that receipt, exactly as returned
and nothing else, to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, falling back to `/output`). The grader
sandbox has no network, so the verified receipt is embedded rather
than re-fetched; no key, webhook, or private link is in this repo.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

## License

MIT
