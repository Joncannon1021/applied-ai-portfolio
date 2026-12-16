# MPP Options V8 | Historical simulation and experimental validation
**Status:** implemented offline simulator with completed December experiment.

## Architecture and stack
Archived underlying minute bars and sampled option quotes → event candidates → eligibility and simulated execution → position lifecycle → configuration-level and daily reports. Python, pandas, NumPy, itertools, CSV and Parquet input. The project consumes historical exports; live brokerage order routing is not part of this simulator. Data acquisition in the wider project uses MooMoo and ThetaData; downloader implementation was not inspected for this portfolio.

## Verified evaluation
November 30–December 11, 2026: 972 configuration rows, 216 positive net results (22.2%), median net result a negative amount, best +[amount withheld]. These are overlapping configurations over ten sessions, not independent trials or evidence of out-of-sample profitability. The best result is a hindsight selection. Coverage, opportunities, trades, daily equity and audit reports are available.

## Contribution
Jonathan set the momentum research objective, directed comparisons of position management and recovery, and questioned arbitrary premium restrictions. AI-assisted implementation. Next: controlled ablation and held-out evaluation without selecting parameters on the evaluation period.

## Public evidence
Aggregate results only; no parameter grid, entry logic, individual contracts or raw quotes disclosed.
