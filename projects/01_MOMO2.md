# MOMO2 | Real-time decision engine
**Status:** operational paper-trading prototype evidenced by archived records through December 15, 2026; independent replay fidelity unresolved.

## Purpose and architecture
Market-data adapter → time-series features → multi-source confirmation → event decision → simulated execution and position state → SQLite observations and CSV events. The launcher reuses an existing execution engine rather than duplicating it.

**Stack:** Python, pandas, SQLite, CSV, JSON, datetime; inherited MooMoo OpenD quote API integration. Historical validation uses archived option quotes and minute bars. No real orders are claimed.

## Evaluation and findings
A read-only query of the December 15 snapshot confirms 31 closed simulated trades, 10 positive outcomes and [amount withheld] recorded aggregate paper P/L before real-world execution costs. This is a short, interrupted observation period, not a sustainable-return claim. In a separate 22-trade audit, recorded P/L was [amount withheld] and archived endpoint prices implied [amount withheld]. This conditional audit does not establish executable fills or independently reproduce decisions.

Across 2,680 recorded scans, only 4 of 43 recorded directional signals matched the default historical bar method; diagnostic bar inference increased this to 27 of 43. Inference uses recorded information and is not an independent predictive test. Recorded-time replay lost [amount withheld]. The mismatch motivated runtime instrumentation rather than parameter optimization.

## Contribution
Jonathan defined the low-frequency, asymmetric-outcome objective, requested historical comparisons, challenged discrepancies and directed preservation of the original strategy while testing execution fidelity. Implementation was AI-assisted; independent authorship of all code is not claimed.

## Evidence and limitations
Database snapshot, source archive and V1–V3 diagnostic CSV reports reviewed. Original screenshots and trading logic withheld. Next milestone: capture exact runtime inputs and independently reproduce decisions.
