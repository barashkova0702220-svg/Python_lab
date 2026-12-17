import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

weights = np.array([20, 30, 40, 25, 15, 35, 10, 45, 50, 20])
values = np.array([40, 60, 70, 50, 30, 65, 20, 80, 90, 35])
capacity = 100.0
n = len(weights)

c = -values.astype(float)
constraints = LinearConstraint(
    A=weights.reshape(1, -1),
    lb=-np.inf,
    ub=capacity
)

bounds = Bounds(
    lb=np.zeros(n),
    ub=np.ones(n)
)
integrality = np.ones(n)

result = milp(
    c=c,
    constraints=constraints,
    bounds=bounds,
    integrality=integrality
)

print("2.1. Статус решения:", result.status, "-", result.message)
x_opt = np.round(result.x).astype(int)
print("\n2.2. Выбранные предметы (x_i = 1):")
selected = []
for i, flag in enumerate(x_opt, start=1):
    if flag == 1:
        selected.append(i)
        print(f"     Предмет {i}: вес={weights[i-1]} кг, ценность={values[i-1]}")

total_weight = int(np.dot(weights, x_opt))
total_value = int(np.dot(values, x_opt))
print(f"\n2.3. Суммарный вес: {total_weight} кг (лимит {int(capacity)} кг)")
print(f"2.4. Суммарная ценность: {total_value}")
print(f"2.5. Проверка через -result.fun: {-result.fun:.2f}")