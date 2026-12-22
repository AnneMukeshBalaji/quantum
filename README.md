# Portfolio selection with QAOA

This Python experiment asks how to select three stocks from a set of five using historical returns and covariance. It separates a **statistics step** that reads a bundled CSV from an **experimental quantum optimization step** that targets a simulator.

## Start with the data

Run these commands from a terminal with Git and Python 3. The statistics step does not require a market-data download or a quantum computing account.

```bash
git clone https://github.com/AnneMukeshBalaji/quantum.git
cd quantum
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install numpy pandas
python compute_stats.py
```

[compute_stats.py](compute_stats.py) reads [data/stock_prices.csv](data/stock_prices.csv) relative to the working directory. It prints the ticker order, mean daily returns and a covariance matrix in that same order. It does not write an intermediate file.

## How the experiment fits together

| Stage | Input and behavior |
| --- | --- |
| [Fetch prices](fetch_data.py) · optional | Requests adjusted closing prices for AAPL, MSFT, GOOGL, AMZN and TSLA using `yfinance`. Running it **replaces** the bundled CSV. |
| [Inspect statistics](compute_stats.py) | Computes percentage changes, drops incomplete rows and summarizes daily returns. |
| [Select stocks](qaoa_portfolio.py) · experimental | Recomputes statistics from the CSV, creates one binary variable per ticker and constrains the selection to exactly three stocks. |

To refresh the data intentionally, install `yfinance` and run `python fetch_data.py` from the repository root. Keep a copy of the original snapshot if you need to reproduce it.

## Solver status and interpretation

The solver uses a Qiskit quadratic program, QAOA with two repetitions and the COBYLA optimizer. The script targets Aer and uses `QuantumInstance` together with `qiskit_algorithms`. The repository does not pin a compatible Qiskit environment. Treat `python qaoa_portfolio.py` as an experimental entry point, not a verified clean-install command.

The script calculates equal-weight portfolio statistics for the selected tickers. Check that three tickers were selected and that the risk-free rate uses the same time period as the returns before interpreting the printed Sharpe ratio. This is a historical modeling exercise, not a backtest or an investment recommendation.
