import numpy as np
from scipy.optimize import minimize

mu = np.array([0.10, 0.12, 0.15])
sigma = np.array([
    [0.04, 0.01, 0.00],
    [0.01, 0.09, 0.02],
    [0.00, 0.02, 0.16],
])
n = len(mu)
target_return = 0.12

def portfolio_variance(w):
    return w @ sigma @ w

constraint_sum = {
    "type": "eq",
    "fun": lambda w: np.sum(w) - 1.0
}

constraint_return = {
    "type": "ineq",
    "fun": lambda w: np.dot(mu, w) - target_return
}

constraints = [constraint_sum, constraint_return]
bounds = [(0.0, 1.0) for _ in range(n)]
w0 = np.array([1.0 / n] * n)

result = minimize(
    fun=portfolio_variance,
    x0=w0,
    method="SLSQP",
    bounds=bounds,
    constraints=constraints,
    options={"disp": True, "maxiter": 200}
)
print("\n3.1. Статус решения:", result.status, "-", result.message)
w_opt = result.x

print("\n3.2. Оптимальные веса портфеля:")
for i, w in enumerate(w_opt, start=1):
    print(f"     w{i} = {w:.6f} ({w*100:.2f}%)")

port_return = np.dot(mu, w_opt)
port_variance = w_opt @ sigma @ w_opt
port_std = np.sqrt(port_variance)

print(f"\n3.3. Сумма весов: {np.sum(w_opt):.6f} (должна быть 1)")
print(f"3.4. Ожидаемая доходность портфеля: {port_return:.6f} (требуется >= {target_return})")
print(f"3.5. Дисперсия портфеля: {port_variance:.6f}")
print(f"3.6. Риск (std): {port_std:.6f}")