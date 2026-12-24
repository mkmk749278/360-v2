# Plan, written before any result was read (24 DEC 2026)
Data: Binance USD-M candles, Jan 2024 - Nov 2026. Each coin is replayed on every sixth day, coins offset, so every calendar day is covered.
Universe: top 100 by previous month's turnover, plus any coin up or down 15% in 24h with $5M turnover (movers, mover paths only), as live.
Signals: the engine's own evaluators, `build_risk_plan`, and the 0.8% / 1 ATR minimum stop. No scoring gate, no router.
Dedupe: one open trade per coin, path and side; same setup not again within 15 minutes.
Outcome: fill at the next 5m open, stop before target inside a bar, 48h limit, 0.07% round trip.
Controls, same side and same stop/target distances: same coin 1-8 days later; another universe coin at the same minute.
Choose on 2024-2025. Confirm once on 2026. A refinement counts only if
(1) net > 0 with a day-clustered 95% interval above zero in 2024-2025, (2) positive in both 2024 and 2025,
(3) positive in 2026 with the interval above zero or at least above the later-control, (4) n >= 200 in 2024-2025.
Filters: BTC 4h with/against; BTC 24h with/against; 1h and 4h EMA21/50 with trade; coin 24h move toward the trade (<0, 0-5, 5-15, 15-30, >30%);
regime label; 24h turnover (<50M, 50-200M, >200M); 15m ATR% terciles; session; strength against BTC over 24h; 15m RSI stretch; market breadth; stop width; confidence; core or mover.
Exits: engine TP1; TP1 with break-even stop; 1.5R, 2R, 3R; stop only with 4h / 24h / 48h time exit; ATR trail (3 x 15m ATR from the peak).
Combination: a boosted-tree model on all the filters, trained only on the past, top fifth of its scores kept.
