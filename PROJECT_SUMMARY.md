# MSCI Equity Index Construction & Rebalancing Engine

**Technical Stack:** Python 3.8+, Pandas, NumPy, SQLAlchemy/SQLite, Matplotlib, Jinja2

---

## Architecture & Design Patterns

• **Hierarchical Index Composition Framework**: Engineered a modular index construction pipeline using data transformation layers (data_loader → index_constructor → backtester) to dynamically compute multi-level equity weightings, free-float adjustments, and sector/country diversification constraints following MSCI methodology rules.

• **Market Cap Weighting Engine with Constraint Propagation**: Implemented sophisticated free-float market capitalization weighting with configurable weight caps and redistribution algorithms using NumPy vectorized operations to enforce portfolio concentration limits and ensure compliance with inclusion thresholds.

• **Transactional Rebalancing State Management**: Designed robust rebalancing lifecycle with explicit state tracking (INITIAL_CONSTRUCTION → PERIODIC_REBALANCE → VALIDATION → PUBLISHED) leveraging immutable data structures and pandas DataFrames to maintain historical audit trails and ensure data consistency across multi-period simulations.

• **Backtesting & Methodology Validation System**: Built a component-based backtesting engine with price simulation using Gaussian random walk models, configurable rebalancing frequencies (quarterly, semi-annual), and financial ratio analysis (P/E, volatility profiling) to validate index construction methodologies against multiple market scenarios.

• **Modular Financial Portfolio Management**: Constructed separation-of-concerns architecture with dedicated modules for data ingestion (data_loader.py), index logic (index_constructor.py), simulation workflows (backtester.py), and results aggregation (results_exporter.py), enabling extensibility for sector constraints, country allocation limits, and dynamic inclusion/exclusion criteria.

• **Configuration-Driven Methodology Framework**: Implemented externalized configuration management (config.py) supporting parameterized inclusion rules (minimum market cap, free-float thresholds), weight cap strategies, and rebalancing schedules to facilitate backtesting of competing MSCI index variants and sensitivity analysis.

• **Performance Analytics & Multi-Dimensional Reporting**:  Engineered results export pipeline generating CSV-based outputs with hierarchical breakdowns (sector weights, country exposure, individual stock allocations) and performance metrics (total return, period-by-period NAV tracking) for post-simulation analysis and compliance reporting.

---

## Key Capabilities

✓ Global equity market data ingestion and validation  
✓ Free-float adjusted market-cap weighting with concentration controls  
✓ Dynamic multi-level rebalancing with scheduled recalibration  
✓ Historical backtesting over configurable time horizons  
✓ Sector and geographic diversification analysis  
✓ Index methodology variant testing and comparison  
✓ Automated CSV export for regulatory documentation  
