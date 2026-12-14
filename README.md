# TrendBriefs Open Reference — Error Codes & Local AI Hardware Specs

A lightweight, zero-dependency MIT reference dataset and CLI lookup utility for common HTTP/Windows error codes and local AI hardware comparisons, maintained alongside the plain-English explainers on [TrendBriefs](https://trendbriefly.com/).

## Contents

- `data/reference.json` — One JSON list with two kinds of entries:
  - `error_code`: HTTP status codes `403`, `404`, `500`, `503` and the Windows Update error `0x80070005`, each with its meaning, a safe check to try before reinstalling, and the MDN / Microsoft source. Full walkthrough: [What Is an Error Code?](https://trendbriefly.com/software/what-is-an-error-code/).
  - `local_ai_hardware`: NVIDIA RTX Spark (N1X, Windows 11 on Arm) vs DGX Spark (GB10, Ubuntu-based DGX OS), from NVIDIA's published specifications (up to 128 GB unified memory, 6,144 Blackwell cores, 1 PFLOP FP4), and an RTX Spark vs Apple Silicon pointer. Full guides: [NVIDIA RTX Spark vs DGX Spark](https://trendbriefly.com/ai/nvidia-rtx-spark-vs-dgx-spark/) and [NVIDIA RTX Spark vs Apple Silicon](https://trendbriefly.com/ai/nvidia-rtx-spark-vs-apple-silicon/).
- `lookup.py` — Zero-dependency Python 3 CLI to query any error code or hardware profile locally.

## Quick Usage

```bash
python3 lookup.py 0x80070005
python3 lookup.py spark
```

## Related Guides

- [TrendBriefs Home](https://trendbriefly.com/) — Plain-English, source-checked explainers for AI tools, software issues, games, and internet trends
- [Game Codes Explained: Keys & How to Redeem](https://trendbriefly.com/games/what-are-game-codes/)
- [What Happened to Dropbox?](https://trendbriefly.com/software/what-happened-to-dropbox/)

## License

MIT
