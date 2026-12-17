import numpy as np
from scipy.optimize import linprog

c = np.array([-29.0, -45.0, 0.0, 0.0])

A_ub = np.array([
    [1.0, -1.0, -3.0, 0.0]
])
b_ub = np.array([5.0])

A_eq = np.array([
    [2.0, 8.0, 1.0, 0.0],
    [4.0, 4.0, 0.0, 1.0]
])
b_eq = np.array([60.0, 60.0])

bounds = [
    (0.0, None),
    (0.0, 5.0),
    (0.0, 0.5),
    (-3.0, None)
]

result = linprog(
    c=c,
    A_ub=A_ub, b_ub=b_ub,
    A_eq=A_eq, b_eq=b_eq,
    bounds=bounds,
    method="highs"
)
print("1.1. Статус решения:", result.status, "-", result.message)
print("\n1.2. Оптимальный план x*:")
for i, val in enumerate(result.x, start=1):
    print(f"     x{i} = {val:.6f}")
profit = -result.fun
print(f"\n1.3. Максимальная прибыль: {profit:.6f} ден. ед.")
print(f"1.4. Проверка: 29*x1 + 45*x2 = {29*result.x[0] + 45*result.x[1]:.6f}")