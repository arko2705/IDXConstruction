# MSCI Equity Index Construction and Rebalancing Simulator

This project simulates the construction and rebalancing of an MSCI-like equity index, incorporating key methodologies such as free-float market capitalization weighting, periodic rebalancing, and backtesting over simulated time periods.

## Features

- **Index Construction**: Builds a market-cap weighted index using free-float adjustments, with optional weight caps.
- **Rebalancing**: Automatically rebalances the index at specified intervals (e.g., quarterly) to maintain proper weights.
- **Backtesting**: Simulates price movements over multiple periods and tracks index performance.
- **Global Coverage**: Includes stocks from various sectors and countries for diversified exposure.
- **Configurable Parameters**: Easily adjust rebalancing frequency, weight caps, and simulation parameters via `config.py`.

## Methodology

1. **Data Preparation**: Load stock data including price, market cap, free float, sector, and country.
2. **Inclusion Criteria**: Filter stocks based on minimum market cap and free float requirements.
3. **Weight Calculation**: Assign weights based on free-float market capitalization, with optional caps to prevent over-concentration.
4. **Rebalancing**: Periodically adjust weights to reflect changes in market caps due to price movements.
5. **Performance Tracking**: Calculate index returns and analyze sector/country breakdowns.

## Files

- `main.py`: Main script for running the simulation.
- `stocks.csv`: Sample stock data with global equities.
- `config.py`: Configuration file for simulation parameters.
- `results/`: Directory for output files (created if `SAVE_RESULTS=True`).
  - `index_performance.csv`: Index value over time.
  - `final_weights.csv`: Final stock weights.
  - `sector_weights.csv`: Sector weight breakdown.
  - `country_weights.csv`: Country weight breakdown.

## Usage

1. Ensure Python and required libraries (pandas, numpy) are installed.
2. Adjust parameters in `config.py` as needed.
3. Run `python main.py` to execute the simulation.
4. View results in the console and saved files.

## Alignment with MSCI Practices

This simulation incorporates:
- Free-float weighting to reflect actual investable shares.
- Periodic rebalancing to maintain index integrity.
- Diversification across sectors and geographies.
- Backtesting for methodology validation.
- Configurable rules for flexibility in testing different approaches.

Note: This is a simplified model for educational purposes. Actual MSCI indexes involve more complex rules, real-time data, and regulatory compliance.