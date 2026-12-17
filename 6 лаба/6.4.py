import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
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


sns.histplot(
    data=df, x="conversion", hue="channel",
    kde=True, bins=20, alpha=0.6, palette="Set2"
)
plt.title("Распределение конверсии по каналам")
plt.xlabel("Конверсия, %")
plt.ylabel("Частота")
plt.tight_layout()
plt.show()

sns.boxplot(
    data=df, x="region", y="revenue", hue="channel", palette="Set3"
)
plt.title("Выручка по регионам и каналам")
plt.xlabel("Регион")
plt.ylabel("Выручка, руб.")
plt.legend(title="Канал", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.show()

sns.violinplot(
    data=df, x="region", y="conversion",
    palette="pastel", inner="quartile"
)
plt.title("Распределение конверсии по регионам")
plt.xlabel("Регион")
plt.ylabel("Конверсия, %")
plt.tight_layout()
plt.show()