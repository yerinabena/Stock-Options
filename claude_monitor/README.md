# Claude independent SMA recovery monitor

Separate from the repo's own monitor (the Vibe agent's code on `main`). This code shares nothing with it.

- `engine.py`: computes 50m/20m/200w/50d SMA episodes from raw Yahoo daily prices. Completed bars only. Rules: (deepest <= -1% or >= 2 bars below) and span >= 60 days, measured on trading dates.
- `monitor.py [lookback_days]`: finds recoveries and new episodes for ledgers A1-A3 (ETFs) and B1-B3 (stocks), and writes `alert.json` and `alert.html`.

A weekly Claude cloud scheduled task runs `monitor.py` and emails the result.
