# compute_stats.py
import pandas as pd
import numpy as np

# Load the cleaned stock prices
prices = pd.read_csv("data/stock_prices.csv", index_col=0, parse_dates=True)

# Compute daily returns
returns = prices.pct_change().dropna()

# Expected returns (mean daily return per stock)
mu = returns.mean().values

# Covariance matrix (risk)
Sigma = returns.cov().values

# List of tickers
tickers = prices.columns.tolist()
N = len(tickers)

# Parameters for portfolio
k = 3                  # Number of stocks to select
risk_aversion = 0.5    # Lambda for risk-return tradeoff

print("Tickers:", tickers)
print("Expected returns:", mu)
print("Covariance matrix:\n", Sigma)
