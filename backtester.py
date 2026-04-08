import numpy as np
from config import PERIODS, REBALANCE_FREQ, VOLATILITY_FACTOR, RANDOM_SEED
from index_constructor import construct_index, rebalance_index

def simulate_prices(stocks):
    """Simulate price changes over time."""
    np.random.seed(RANDOM_SEED)  # For reproducibility
    prices = {}
    for stock in stocks["Stock"]:
        initial_price = stocks[stocks["Stock"] == stock]["Price"].iloc[0]
        prices[stock] = [initial_price]
        vol = stocks[stocks["Stock"] == stock]["Volatility"].iloc[0]
        for _ in range(PERIODS):
            change = np.random.normal(0, vol * VOLATILITY_FACTOR)
            new_price = prices[stock][-1] * (1 + change)
            prices[stock].append(max(new_price, 0.01))  # Prevent negative prices
    return prices

def backtest_index(stocks):
    """Run the backtesting simulation."""
    print(f"\nStarting backtest for {PERIODS} periods...")
    print(f"Rebalancing every {REBALANCE_FREQ} periods")
    
    index_values = [1000.0]  # Starting index value
    prices = simulate_prices(stocks)
    current_index = construct_index(stocks)
    print(f"Initial index constructed with {len(current_index)} stocks")

    for period in range(1, PERIODS + 1):
        # FIXED: Pass current_index instead of stocks
        if period % REBALANCE_FREQ == 0:
            print(f"  Period {period}: Rebalancing index...")
            current_index = rebalance_index(current_index, prices, period)

        # Calculate weighted return
        returns = np.array([(prices[stock][period] / prices[stock][period-1]) - 1
                           for stock in current_index["Stock"]])
        weighted_return = np.dot(current_index["Weight"], returns)
        new_value = index_values[-1] * (1 + weighted_return)
        index_values.append(new_value)

    total_return = ((index_values[-1] / index_values[0]) - 1) * 100
    print(f"\nBacktest complete!")
    print(f"  Final index value: {index_values[-1]:.2f}")
    print(f"  Total return: {total_return:.2f}%")
    
    return index_values, prices, current_index

def calculate_performance_metrics(index_values):
    """Calculate additional performance metrics."""
    index_array = np.array(index_values)
    
    # Calculate returns
    period_returns = (index_array[1:] / index_array[:-1]) - 1
    
    # Basic statistics
    total_return = (index_array[-1] / index_array[0] - 1) * 100
    annualized_return = ((1 + total_return/100) ** (12/PERIODS) - 1) * 100 if PERIODS > 0 else 0
    volatility = np.std(period_returns) * np.sqrt(12) * 100
    sharpe_ratio = (annualized_return / 100) / (volatility / 100) if volatility > 0 else 0
    
    metrics = {
        'total_return_pct': total_return,
        'annualized_return_pct': annualized_return,
        'volatility_pct': volatility,
        'sharpe_ratio': sharpe_ratio,
        'max_value': np.max(index_array),
        'min_value': np.min(index_array),
        'periods': len(index_values)
    }
    
    return metrics