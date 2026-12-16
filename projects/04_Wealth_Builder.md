# Wealth Builder V20 | Long-horizon simulation engine
**Status:** source implementation verified; completed full-run output not available in reviewed materials. Earlier smoke-test completion is reported in project history, not independently reproduced here.

## Architecture and stack
Local historical CSV inputs → adjusted-price alignment and synthetic history → vectorized multi-start simulation → allocation and rebalancing → horizon-specific return and drawdown reports. Python, NumPy, pandas, itertools, pathlib. Offline; no network API calls or orders in V20. Uses adjusted ETF histories and Treasury-rate inputs. A separate restoration script is available for synthetic historical series.

## Testing and limitations
Source includes input uniqueness/finite-value assertions, a reduced test mode, prior-close decision timing, transaction-cost sensitivity and multiple investment horizons. Synthetic pre-inception history is model-dependent; no verified return figure is presented. The implemented V20 is not a broad multi-asset rotation engine.

## Contribution
Jonathan specified long-term wealth-building objectives, benchmark comparisons and the need to evaluate risk across market regimes. AI-assisted development. Next: recover actual output, verify synthetic assumptions and benchmark methodology.
