import numpy as np
import pandas as pd
import plotly.express as px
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
df["week"] = df["date"].dt.isocalendar().week.astype(int)
df["week_str"] = "Неделя " + df["week"].astype(str)

df_line = df.groupby(["date", "channel"], as_index=False).agg(
    revenue=("revenue", "sum"),
    users=("users", "sum")
)
fig_line = px.line(
    df_line, x="date", y="revenue", color="channel",
    hover_data=["users"],
    title="Выручка по каналам (интерактивно)",
    labels={"revenue": "Выручка, руб.", "date": "Дата"}
)
fig_line.update_layout(hovermode="x unified")
fig_line.show()

fig_scatter = px.scatter(
    df, x="users", y="revenue",
    size="users", color="region",
    hover_data=["channel", "conversion", "date"],
    title="Users vs Revenue: размер=users, цвет=region",
    labels={"users": "Пользователи", "revenue": "Выручка"}
)
fig_scatter.show()


fig_anim = px.scatter(
    df, x="users", y="revenue",
    color="region", size="conversion",
    animation_frame="week_str", animation_group="region",
    hover_data=["channel", "date"],
    title="Анимация: Users vs Revenue по неделям",
    labels={"users": "Пользователи", "revenue": "Выручка"}
)
fig_anim.show()

fig_scatter.write_html(
    "scatter_interactive.html",
    include_plotlyjs="cdn",
    full_html=True
)
print("6.4. График сохранён: scatter_interactive.html")