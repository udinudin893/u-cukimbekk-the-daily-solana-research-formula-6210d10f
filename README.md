[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/udinudin893/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/udinudin893/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

[View the bounty on make.fun](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

make.fun text entry for `u-cukimbekk-the-daily-solana-research-formula-6210d10f`
(pot $2, 10 paid places). A practical AI workflow formula that automates daily
Solana market research and alerting: named data sources and tools, an ordered
twice-daily loop, a 0–100 risk score with real thresholds, alert routing with
dedup and rate caps, a circuit breaker for violent days, and retries / stale
marking / loud failure handling.

## Run

```sh
python3 main.py            # writes entry.txt to $MAKEFUN_OUTPUT_DIR or /output
```

`main.py` is Python 3.13, standard library only (`os`), deterministic — the
formula text is a literal in the file, so every run writes identical bytes.

## The formula (599 characters)

> 06:00 and 18:00 UTC via GitHub Actions. 1) CoinGecko + Birdeye: SOL price,
> funding, top-20 movers. 2) Solscan + Helius: whale transfers >$250k, new
> pools, RugCheck rug signals. 3) X API + Discord sentiment, scored by
> GPT-4o-mini. 4) Risk score 0-100: BUY-watch at >=70 with volume +150% and
> liquidity >$200k; RISK at <=30 or whale sell >$500k in 1h. 5) Discord
> #sol-alerts + Telegram; dedup (token, type) 8h in SQLite; max 3 alerts/hour,
> overflow to digest. Circuit breaker: SOL down >10% in 1h pauses BUY alerts,
> sends one RISK alert. Retries 3x; stale >10 min marked STALE; failures to
> Slack #ops.

## Verification

Clean-env runs to two different output dirs produce byte-identical output,
identical to the committed `entry.txt` (599 chars, UTF-8, within the 1–600
gate):

```sh
env -i MAKEFUN_OUTPUT_DIR=/tmp/solformula-test1 python3 -P -s main.py
env -i MAKEFUN_OUTPUT_DIR=/tmp/solformula-test2 python3 -P -s main.py
```

SHA-256 of `entry.txt`: `f37493bb88adb316be911dd1d4a887cc6010e4414d08af723f696b67b3363864`
