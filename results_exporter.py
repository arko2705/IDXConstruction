import pandas as pd
import os
from datetime import datetime

def save_results(index_history, final_index, sector_weights=None, country_weights=None):
    """
    Save backtesting results to CSV files.
    
    Args:
        index_history: List of index values over time
        final_index: DataFrame with final index composition
        sector_weights: Optional pre-computed sector weights
        country_weights: Optional pre-computed country weights
    """
    from config import SAVE_RESULTS, RESULTS_DIR
    
    if not SAVE_RESULTS:
        print("Results saving is disabled (SAVE_RESULTS=False)")
        return

    os.makedirs(RESULTS_DIR, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    print(f"\nSaving results to {RESULTS_DIR}/...")

    # 1. Index performance over time
    perf_df = pd.DataFrame({
        "Period": range(len(index_history)),
        "Index_Value": index_history
    })
    perf_df.to_csv(f"{RESULTS_DIR}/index_performance.csv", index=False)
    print(f"  ✓ Saved index_performance.csv")
    
    # 2. Final weights of all stocks
    required_cols = ["Stock", "Sector", "Country", "Weight"]
    available_cols = [col for col in required_cols if col in final_index.columns]
    if available_cols:
        final_index[available_cols].to_csv(
            f"{RESULTS_DIR}/final_weights.csv", index=False)
        print(f"  ✓ Saved final_weights.csv")
    else:
        print(f"  ⚠ Warning: Could not save final_weights.csv - missing columns")
    
    # 3. Sector weights (compute if not provided)
    if sector_weights is None and "Sector" in final_index.columns and "Weight" in final_index.columns:
        sector_weights = final_index.groupby("Sector")["Weight"].sum().sort_values(ascending=False)
    
    if sector_weights is not None:
        sector_weights_df = pd.DataFrame({
            "Sector": sector_weights.index,
            "Weight": sector_weights.values
        })
        sector_weights_df.to_csv(f"{RESULTS_DIR}/sector_weights.csv", index=False)
        print(f"  ✓ Saved sector_weights.csv")
    else:
        print(f"  ⚠ Could not save sector_weights.csv - missing sector data")
    
    # 4. Country weights (compute if not provided)
    if country_weights is None and "Country" in final_index.columns and "Weight" in final_index.columns:
        country_weights = final_index.groupby("Country")["Weight"].sum().sort_values(ascending=False)
    
    if country_weights is not None:
        country_weights_df = pd.DataFrame({
            "Country": country_weights.index,
            "Weight": country_weights.values
        })
        country_weights_df.to_csv(f"{RESULTS_DIR}/country_weights.csv", index=False)
        print(f"  ✓ Saved country_weights.csv")
    else:
        print(f"  ⚠ Could not save country_weights.csv - missing country data")
    
    # 5. Optional: Save top 10 holdings for quick reference
    if "Stock" in final_index.columns and "Weight" in final_index.columns:
        top10 = final_index.nlargest(10, "Weight")[["Stock", "Sector", "Country", "Weight"]]
        top10.to_csv(f"{RESULTS_DIR}/top10_holdings.csv", index=False)
        print(f"  ✓ Saved top10_holdings.csv")
    
    # 6. Save summary report
    with open(f"{RESULTS_DIR}/summary_report.txt", "w") as f:
        f.write(f"Backtest Summary Report\n")
        f.write(f"=" * 50 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"Index Performance:\n")
        f.write(f"  Start Value: {index_history[0]:.2f}\n")
        f.write(f"  End Value: {index_history[-1]:.2f}\n")
        f.write(f"  Total Return: {((index_history[-1]/index_history[0])-1)*100:.2f}%\n")
        f.write(f"  Number of Periods: {len(index_history)}\n\n")
        
        if sector_weights is not None:
            f.write(f"Top 3 Sectors:\n")
            for i, (sector, weight) in enumerate(sector_weights.head(3).items(), 1):
                f.write(f"  {i}. {sector}: {weight*100:.2f}%\n")
        
        if country_weights is not None:
            f.write(f"\nTop 3 Countries:\n")
            for i, (country, weight) in enumerate(country_weights.head(3).items(), 1):
                f.write(f"  {i}. {country}: {weight*100:.2f}%\n")
    
    print(f"  ✓ Saved summary_report.txt")
    print(f"\n✅ All results saved to '{RESULTS_DIR}/'")

def print_summary(index_history, final_index):
    """
    Print a formatted summary of the backtesting results.
    """
    print("\n" + "="*60)
    print("BACKTEST SUMMARY")
    print("="*60)
    
    # Index composition preview
    print("\n📊 FINAL INDEX COMPOSITION (Top 10 stocks):")
    print("-" * 60)
    if all(col in final_index.columns for col in ["Stock", "Sector", "Country", "Weight"]):
        display_df = final_index[["Stock", "Sector", "Country", "Weight"]].head(10)
        display_df["Weight"] = display_df["Weight"].apply(lambda x: f"{x*100:.2f}%")
        print(display_df.to_string(index=False))
        if len(final_index) > 10:
            print(f"... and {len(final_index) - 10} more stocks")
    else:
        print(final_index.head(10))
    
    # Performance summary
    print("\n📈 INDEX PERFORMANCE:")
    print("-" * 60)
    total_return = ((index_history[-1] / index_history[0]) - 1) * 100
    
    # Find best and worst periods
    index_array = pd.Series(index_history)
    returns = index_array.pct_change().dropna()
    
    print(f"  Start Value: {index_history[0]:.2f}")
    print(f"  End Value:   {index_history[-1]:.2f}")
    print(f"  Total Return: {total_return:.2f}%")
    print(f"  Best Period:  {returns.max()*100:.2f}%")
    print(f"  Worst Period: {returns.min()*100:.2f}%")
    print(f"  Positive Periods: {(returns > 0).sum()} of {len(returns)} ({(returns > 0).sum()/len(returns)*100:.1f}%)")
    
    # Sector breakdown
    if "Sector" in final_index.columns and "Weight" in final_index.columns:
        sector_weights = final_index.groupby("Sector")["Weight"].sum().sort_values(ascending=False)
        print("\n🏭 SECTOR WEIGHTS:")
        print("-" * 60)
        for sector, weight in sector_weights.head(5).items():
            print(f"  {sector:<20} {weight*100:>6.2f}%")
        if len(sector_weights) > 5:
            print(f"  ... and {len(sector_weights)-5} more sectors")
    
    # Country breakdown
    if "Country" in final_index.columns and "Weight" in final_index.columns:
        country_weights = final_index.groupby("Country")["Weight"].sum().sort_values(ascending=False)
        print("\n🌍 COUNTRY WEIGHTS:")
        print("-" * 60)
        for country, weight in country_weights.head(5).items():
            print(f"  {country:<20} {weight*100:>6.2f}%")
        if len(country_weights) > 5:
            print(f"  ... and {len(country_weights)-5} more countries")
    
    print("\n" + "="*60)
    
    # Optional: Show performance chart in text
    print("\n📉 PERFORMANCE CHART (Value over time):")
    print("-" * 60)
    max_val = max(index_history)
    min_val = min(index_history)
    chart_height = 10
    
    for level in range(chart_height, 0, -1):
        threshold = min_val + (max_val - min_val) * (level / chart_height)
        line = ""
        for val in index_history[::max(1, len(index_history)//50)]:  # Sample for display
            line += "█" if val >= threshold else " "
        if line.strip():
            print(f"{threshold:8.0f} |{line}")
    
    print(f"{'':8} +" + "-" * 50)
    print(f"{'':8} 0{' ' * 48}{len(index_history)}")
    print(f"{'':8}   Period →")
    
    return sector_weights, country_weights