# Configuration for MSCI-like Index Construction and Backtesting

# Backtesting parameters
PERIODS = 12
REBALANCE_FREQ = 3
VOLATILITY_FACTOR = 0.02

# Index construction parameters
MAX_WEIGHT = 0.10
MIN_MARKET_CAP = 0  # Changed from 1000 to 0
REQUIRED_FREE_FLOAT = 0.0  # Changed from 0.10 to 0.0

# Output settings
SAVE_RESULTS = True
RESULTS_DIR = "results"

# Random seed for reproducibility
RANDOM_SEED = 42