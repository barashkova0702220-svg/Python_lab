import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

np.random.seed(42)
dates = pd.date_range(start="2024-01-01", periods=365, freq="D")
n = len(dates)
users = np.random.randint(500, 5000, size=n)
revenue = np.round(users * np.random.uniform(2, 5, size=n) + np.random.normal(0, 1000, n), 2)
df = pd.DataFrame({"date": dates, "revenue": revenue, "users": users})

mpl.rcParams["font.family"] = "DejaVu Sans"
mpl.rcParams["axes.unicode_minus"] = False

plt.style.use("seaborn-v0_8-whitegrid")

fig, ax1 = plt.subplots(figsize=(12, 5))
color1 = "tab:blue"
ax1.plot(df["date"], df["revenue"], color=color1, label="Выручка")
ax1.set_xlabel("Дата")
ax1.set_ylabel("Выручка, руб.", color=color1)
ax1.tick_params(axis="y", labelcolor=color1)

ax2 = ax1.twinx()
color2 = "tab:red"
ax2.plot(df["date"], df["users"], color=color2, label="Пользователи")
ax2.set_ylabel("Пользователи, чел.", color=color2)
ax2.tick_params(axis="y", labelcolor=color2)


max_idx = df["revenue"].idxmax()
max_date = df.loc[max_idx, "date"]
max_rev = df.loc[max_idx, "revenue"]
ax1.annotate(
    f"Максимум: {max_rev:,.0f} руб.",
    xy=(max_date, max_rev),
    xytext=(max_date, max_rev * 1.15),
    arrowprops=dict(arrowstyle="->", color="black"),
    fontsize=10, ha="center"
)

ax1.set_title("Выручка и пользователи по времени (две оси Y)")
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")
plt.tight_layout()

plt.savefig("revenue_users.png", dpi=150, bbox_inches="tight")
plt.savefig("revenue_users.svg", dpi=150, bbox_inches="tight")
plt.show()
print("Сохранено: revenue_users.png, revenue_users.svg")