import pandas as pd
from config import MIN_MARKET_CAP, REQUIRED_FREE_FLOAT

def load_and_preprocess_data(file_path="stocks.csv"):
    """
    Load stock data and perform initial preprocessing.
    """
    try:
        df = pd.read_csv(file_path)
        print(f"✓ Loaded {len(df)} stocks from {file_path}")
    except FileNotFoundError:
        raise FileNotFoundError(f"Could not find {file_path}. Please ensure the file exists.")
    except Exception as e:
        raise Exception(f"Error reading {file_path}: {e}")
    
    # Required columns check
    required_cols = ['Stock', 'Price', 'MarketCap', 'PE', 'Volatility', 'FreeFloat', 'Sector', 'Country']
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    # Ensure numeric types
    numeric_cols = ['Price', 'MarketCap', 'PE', 'Volatility', 'FreeFloat']
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Drop rows with NaN values in critical columns
    initial_rows = len(df)
    df = df.dropna(subset=numeric_cols + ['Stock'])
    if len(df) < initial_rows:
        print(f"⚠ Warning: Dropped {initial_rows - len(df)} rows with missing numeric data")

    # Calculate derived columns
    df["Shares"] = df["MarketCap"] / df["Price"]
    df["FreeFloatMarketCap"] = df["MarketCap"] * df["FreeFloat"]
    
    # Validate calculations
    if (df["Shares"] <= 0).any():
        print("⚠ Warning: Some stocks have zero or negative shares")
    
    return df

def filter_stocks(df):
    """
    Apply inclusion criteria to filter stocks.
    """
    original_count = len(df)
    
    # Apply minimum market cap filter (MIN_MARKET_CAP is in millions)
    df = df[df["FreeFloatMarketCap"] >= MIN_MARKET_CAP * 1e6]
    
    # Apply minimum free float filter
    df = df[df["FreeFloat"] >= REQUIRED_FREE_FLOAT]
    
    # Additional filters for data quality
    df = df[df["Price"] > 0]
    df = df[df["Volatility"] > 0]
    
    filtered_count = len(df)
    print(f"\n📊 Filter Results:")
    print(f"  Before: {original_count} stocks")
    print(f"  After:  {filtered_count} stocks")
    print(f"  Removed: {original_count - filtered_count} stocks")
    print(f"\n  Filter criteria:")
    print(f"    - Min market cap: ${MIN_MARKET_CAP}M")
    print(f"    - Min free float: {REQUIRED_FREE_FLOAT*100}%")
    
    if len(df) == 0:
        raise ValueError("No stocks passed the filters. Please adjust MIN_MARKET_CAP or REQUIRED_FREE_FLOAT in config.py")
    
    return df.reset_index(drop=True)