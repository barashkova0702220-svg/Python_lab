import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

np.random.seed(42)
dates = pd.date_range(start="2024-01-01", periods=365, freq="D")
n = len(dates)
channels = np.random.choice(["organic", "ads", "email", "social"], size=n)
regions = np.random.choice(["North", "South", "East", "West"], size=n)
users = np.random.randint(500, 5000, size=n)
revenue = np.round(users * np.random.uniform(2, 5, size=n) + np.random.normal(0, 1000, n), 2)
conversion = np.round(np.random.uniform(1, 10, size=n), 2)
df = pd.DataFrame({
    "date": dates, "revenue": revenue, "users": users,
    "conversion": conversion, "channel": channels, "region": regions
})


fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(df["date"], df["revenue"], color="tab:blue", linewidth=1)
ax.set_title("Выручка по времени")
ax.set_xlabel("Дата")
ax.set_ylabel("Выручка, руб.")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["conversion"], bins=30, color="tab:orange", edgecolor="black")
ax.set_title("Распределение конверсии")
ax.set_xlabel("Конверсия, %")
ax.set_ylabel("Частота")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(df["users"], df["revenue"], alpha=0.6, color="tab:green")
ax.set_title("Связь пользователей и выручки")
ax.set_xlabel("Пользователи, чел.")
ax.set_ylabel("Выручка, руб.")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].plot(df["date"], df["revenue"], color="tab:blue")
axes[0].set_title("Выручка по времени")
axes[0].set_xlabel("Дата")
axes[0].set_ylabel("Выручка")

axes[1].hist(df["conversion"], bins=30, color="tab:orange")
axes[1].set_title("Распределение конверсии")
axes[1].set_xlabel("Конверсия, %")
axes[1].set_ylabel("Частота")

axes[2].scatter(df["users"], df["revenue"], alpha=0.6, color="tab:green")
axes[2].set_title("Users vs Revenue")
axes[2].set_xlabel("Пользователи")
axes[2].set_ylabel("Выручка")

plt.tight_layout()
plt.show()