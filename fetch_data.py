
import yfinance as yf
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]

# Download data
data = yf.download(tickers, start="2015-01-01", end="2025-12-31", group_by='ticker', auto_adjust=True)

# If multi-level columns (default for multiple tickers)
if isinstance(data.columns, pd.MultiIndex):
    # Extract the 'Close' prices for each ticker
    price_data = pd.DataFrame({ticker: data[ticker]["Close"] for ticker in tickers})
else:
    # Single-level columns
    price_data = data.copy()

# Save CSV
price_data.to_csv("data/stock_prices.csv")
print("Stock prices downloaded and saved to data/stock_prices.csv")
print(price_data.head())
