# qaoa_portfolio.py
import pandas as pd
import numpy as np
from qiskit import Aer
from qiskit.utils import QuantumInstance
from qiskit_algorithms import QAOA
from qiskit_algorithms.optimizers import COBYLA
from qiskit_optimization import QuadraticProgram
from qiskit_optimization.algorithms import MinimumEigenOptimizer

# ---------------------------
# Load computed stats from Step 2
# ---------------------------
prices = pd.read_csv("data/stock_prices.csv", index_col=0, parse_dates=True)
returns = prices.pct_change().dropna()
mu = returns.mean().values
Sigma = returns.cov().values
tickers = prices.columns.tolist()
N = len(tickers)

# ---------------------------
# Portfolio parameters
# ---------------------------
k = 3                   # number of stocks to pick
risk_aversion = 0.5     # lambda
penalty = 10            # constraint weight

# ---------------------------
# Build QUBO
# ---------------------------
qp = QuadraticProgram()
for ticker in tickers:
    qp.binary_var(name=ticker)

# Linear term: -expected return + penalty
linear = {tickers[i]: -mu[i] + penalty*(1-2*k) for i in range(N)}

# Quadratic term: risk + penalty
quadratic = {}
for i in range(N):
    for j in range(i, N):
        val = risk_aversion * Sigma[i,j]
        if i != j:
            val *= 2
        val += 2*penalty
        quadratic[(tickers[i], tickers[j])] = val

qp.minimize(linear=linear, quadratic=quadratic)

# Constraint: select exactly k stocks
qp.linear_constraint(linear={tickers[i]: 1 for i in range(N)}, sense='==', rhs=k, name='pick_k')

# ---------------------------
# Run QAOA
# ---------------------------
backend = Aer.get_backend('aer_simulator_statevector')
quantum_instance = QuantumInstance(backend)
qaoa = QAOA(optimizer=COBYLA(maxiter=200), reps=2, quantum_instance=quantum_instance)
optimizer = MinimumEigenOptimizer(qaoa)
result = optimizer.solve(qp)

# ---------------------------
# Show results
# ---------------------------
print("\nOptimal portfolio selection:")
selected = []
for stock, val in zip(tickers, result.x):
    if val > 0.5:
        print(f"  {stock}")
        selected.append(stock)

# Expected return, volatility, Sharpe ratio
w = 1/len(selected) if selected else 0
expected_return = sum(mu[i]*w for i, x in enumerate(result.x) if x > 0.5)
volatility = np.sqrt(sum(Sigma[i,j]*w*w for i in range(N) for j in range(N) if result.x[i]>0.5 and result.x[j]>0.5))
r_f = 0.01  # risk-free rate
sharpe = (expected_return - r_f)/volatility if volatility != 0 else 0

print(f"\nExpected return: {expected_return:.4f}")
print(f"Volatility: {volatility:.4f}")
print(f"Sharpe ratio: {sharpe:.4f}")
