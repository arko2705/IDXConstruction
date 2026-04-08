import numpy as np
from config import MAX_WEIGHT

def construct_index(stocks):
    """
    Construct the index with market-cap weighting and caps.
    Returns a DataFrame with stocks and their weights.
    """
    # Sort by free-float market cap descending
    stocks = stocks.sort_values("FreeFloatMarketCap", ascending=False)
    
    # Calculate raw weights based on free-float market cap
    total_ffmc = stocks["FreeFloatMarketCap"].sum()
    stocks = stocks.copy()
    stocks["Weight"] = stocks["FreeFloatMarketCap"] / total_ffmc
    
    # Apply weight cap if specified (MAX_WEIGHT < 1.0 means capping is active)
    if MAX_WEIGHT < 1.0:
        # Cap weights at MAX_WEIGHT
        capped_weights = np.minimum(stocks["Weight"], MAX_WEIGHT)
        
        # Calculate total excess weight that needs redistribution
        excess = (stocks["Weight"] - capped_weights).sum()
        
        if excess > 0:
            # Find stocks that are below the cap (available to receive extra weight)
            below_cap_mask = stocks["Weight"] < MAX_WEIGHT
            
            if below_cap_mask.any():
                # Calculate total weight of below-cap stocks after capping
                total_below_cap_weight = capped_weights[below_cap_mask].sum()
                
                if total_below_cap_weight > 0:
                    # Redistribute excess proportionally to below-cap stocks
                    redistribution_factor = 1 + (excess / total_below_cap_weight)
                    capped_weights[below_cap_mask] *= redistribution_factor
                    
                    # After redistribution, some stocks might exceed the cap again
                    # Apply a second capping (iterative approach)
                    capped_weights = np.minimum(capped_weights, MAX_WEIGHT)
        
        stocks["Weight"] = capped_weights
    
    # Final renormalization to ensure weights sum to 1.0
    stocks["Weight"] = stocks["Weight"] / stocks["Weight"].sum()
    
    # Validate weights
    if not np.isclose(stocks["Weight"].sum(), 1.0, rtol=1e-6):
        print(f"Warning: Weights sum to {stocks['Weight'].sum():.6f}, adjusting...")
        stocks["Weight"] = stocks["Weight"] / stocks["Weight"].sum()
    
    # Check for any negative weights
    if (stocks["Weight"] < 0).any():
        raise ValueError("Negative weights detected in index construction")
    
    return stocks

def rebalance_index(current_index, prices, period):
    """
    Rebalance the index based on updated prices.
    
    Args:
        current_index: DataFrame with current index composition
        prices: Dictionary of price history for each stock
        period: Current period number
    """
    # Get current prices for all stocks in the index
    stocks_copy = current_index.copy()
    
    # Update prices
    stocks_copy["Current_Price"] = stocks_copy["Stock"].map(
        lambda x: prices[x][period] if period < len(prices[x]) else prices[x][-1]
    )
    
    # Recalculate market cap based on new prices
    # Note: Shares remain constant between rebalancing
    stocks_copy["MarketCap"] = stocks_copy["Shares"] * stocks_copy["Current_Price"]
    stocks_copy["FreeFloatMarketCap"] = stocks_copy["MarketCap"] * stocks_copy["FreeFloat"]
    
    # Reconstruct index with updated market caps
    return construct_index(stocks_copy)