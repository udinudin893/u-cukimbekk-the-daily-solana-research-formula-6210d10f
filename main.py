import os

TEXT = (
    "06:00 and 18:00 UTC via GitHub Actions. 1) CoinGecko + Birdeye: SOL price, funding, top-20 movers. "
    "2) Solscan + Helius: whale transfers >$250k, new pools, RugCheck rug signals. "
    "3) X API + Discord sentiment, scored by GPT-4o-mini. 4) Risk score 0-100: BUY-watch at >=70 with volume +150% and liquidity >$200k; "
    "RISK at <=30 or whale sell >$500k in 1h. "
    "5) Discord #sol-alerts + Telegram; dedup (token, type) 8h in SQLite; max 3 alerts/hour, overflow to digest. "
    "Circuit breaker: SOL down >10% in 1h pauses BUY alerts, sends one RISK alert. "
    "Retries 3x; stale >10 min marked STALE; failures to Slack #ops."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
