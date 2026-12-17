import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import warnings
warnings.filterwarnings("ignore")

np.random.seed(42)
dates = pd.date_range(start="2026-01-01", periods=365, freq="D")
n = len(dates)
kanal = np.random.choice(["organic", "ads", "email", "social"], size=n)
regions = np.random.choice(["North", "South", "East", "West"], size=n)
users = np.random.randint(500, 5000, size=n)
revenue = users * np.random.uniform(2, 5, size=n) + np.random.normal(0, 1000, n)
revenue = np.round(revenue, 2)
conversion = np.round(np.random.uniform(1, 10, size=n), 2)

df = pd.DataFrame({
    "date": dates,
    "revenue": revenue,
    "users": users,
    "conversion": conversion,
    "channel": kanal,
    "region": regions
})

print("1.1. Размер датасета:", df.shape)
print("\n1.2. Типы данных:\n", df.dtypes)
print("\n1.3. Первые 5 строк:\n", df.head())
print("\n1.4. Пропуски:\n", df.isna().sum())
print("\n1.5. Описательные статистики:\n", df.describe())