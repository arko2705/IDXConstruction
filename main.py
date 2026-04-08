from data_loader import load_and_preprocess_data, filter_stocks
from backtester import backtest_index, calculate_performance_metrics
from results_exporter import save_results, print_summary
from config import SAVE_RESULTS, RESULTS_DIR, PERIODS
import pandas as pd
import os
import sys

def main():
    """
    Main function to run the MSCI-like index backtest.
    """
    print("="*60)
    print("MSCI-LIKE INDEX BACKTESTER")
    print("="*60)
    
    try:
        # Step 1: Load and preprocess data
        print("\n[1/4] Loading and preprocessing data...")
        df = load_and_preprocess_data("stocks.csv")
        print(f"  Loaded {len(df)} stocks")
        
        # Step 2: Filter stocks based on criteria
        print("\n[2/4] Filtering stocks based on inclusion criteria...")
        df = filter_stocks(df)
        print(f"  {len(df)} stocks passed filters")
        
        # Display basic statistics of filtered stocks
        if len(df) > 0:
            print(f"\n  Market Cap Range: ${df['MarketCap'].min()/1e9:.1f}B - ${df['MarketCap'].max()/1e9:.1f}B")
            print(f"  Sectors represented: {df['Sector'].nunique()}")
            print(f"  Countries represented: {df['Country'].nunique()}")
        
        # Step 3: Run backtest
        print("\n[3/4] Running backtest simulation...")
        index_history, price_history, final_index = backtest_index(df)
        
        # Step 4: Calculate additional metrics
        print("\n[4/4] Calculating performance metrics...")
        metrics = calculate_performance_metrics(index_history)
        
        # Print detailed summary
        print_summary(index_history, final_index)
        
        # Print additional metrics
        print("\n📊 ADDITIONAL METRICS:")
        print("-" * 60)
        print(f"  Annualized Return: {metrics['annualized_return_pct']:.2f}%")
        print(f"  Volatility: {metrics['volatility_pct']:.2f}%")
        print(f"  Sharpe Ratio: {metrics['sharpe_ratio']:.2f}")
        print(f"  Max Value: {metrics['max_value']:.2f}")
        print(f"  Min Value: {metrics['min_value']:.2f}")
        
        # Save results (this handles everything - no duplicate code needed)
        save_results(index_history, final_index)
        
        # Optional: Export performance metrics to CSV
        if SAVE_RESULTS:
            metrics_df = pd.DataFrame([metrics])
            metrics_df.to_csv(f"{RESULTS_DIR}/performance_metrics.csv", index=False)
            print(f"  ✓ Saved performance_metrics.csv")
        
        print("\n✅ Backtest completed successfully!")
        
        # Return results for potential further analysis
        return index_history, price_history, final_index, metrics
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print("Please ensure 'stocks.csv' exists in the current directory.")
        sys.exit(1)
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

def quick_test():
    """
    Quick test function to verify the setup with sample data.
    Useful for testing without a real CSV file.
    """
    print("Creating sample data for testing...")
    
    # Create sample stock data
    sample_data = {
        'Stock': ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'JPM', 'V', 'JNJ', 'WMT', 'PG'],
        'Price': [150.0, 320.0, 110.0, 130.0, 200.0, 140.0, 220.0, 160.0, 140.0, 145.0],
        'MarketCap': [2800000000000, 2400000000000, 1500000000000, 1400000000000, 600000000000, 
                     400000000000, 450000000000, 420000000000, 380000000000, 350000000000],
        'PE': [28, 32, 25, 60, 70, 12, 30, 23, 25, 22],
        'Volatility': [0.25, 0.22, 0.28, 0.30, 0.45, 0.18, 0.20, 0.15, 0.17, 0.16],
        'FreeFloat': [0.85, 0.90, 0.88, 0.92, 0.80, 0.82, 0.86, 0.89, 0.84, 0.87],
        'Sector': ['Technology', 'Technology', 'Technology', 'Consumer', 'Consumer', 
                   'Financials', 'Financials', 'Healthcare', 'Consumer', 'Consumer'],
        'Country': ['US', 'US', 'US', 'US', 'US', 'US', 'US', 'US', 'US', 'US']
    }
    
    df = pd.DataFrame(sample_data)
    df.to_csv("stocks.csv", index=False)
    print("Sample 'stocks.csv' created with 10 stocks!")
    print("Run the main function again to backtest with this data.")

if __name__ == "__main__":
    # Check if stocks.csv exists
    if not os.path.exists("stocks.csv"):
        print("⚠ Warning: 'stocks.csv' not found!")
        response = input("Create sample data for testing? (y/n): ")
        if response.lower() == 'y':
            quick_test()
            print("\n" + "="*60)
            main()
        else:
            print("Please create 'stocks.csv' with the required columns and run again.")
            print("\nRequired columns:")
            print("Stock, Price, MarketCap, PE, Volatility, FreeFloat, Sector, Country")
    else:
        main()