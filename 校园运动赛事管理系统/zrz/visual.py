import pandas as pd
import matplotlib.pyplot as plt

# -------------------- 解决中文乱码 --------------------
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# -------------------- 读取清洗后的数据 --------------------
df = pd.read_excel("校园赛事清洗后数据.xlsx")

# -------------------- 创建 2×2 可视化看板 --------------------
fig, axes = plt.subplots(2, 2, figsize=(16, 10))
fig.suptitle("校园运动赛事数据可视化看板", fontsize=20, fontweight="bold")

# 1. 赛事类型分布（饼图）
ax1 = axes[0, 0]
type_cnt = df["赛事类型"].value_counts()
ax1.pie(type_cnt, labels=type_cnt.index, autopct="%1.1f%%", colors=["#4285F4","#0F9D58","#F4B400"])
ax1.set_title("赛事类型分布", fontsize=14)

# 2. 各院系参赛总人数（柱状图）
ax2 = axes[0, 1]
dept_cnt = df.groupby("参赛院系")["参赛人数"].sum().sort_values(ascending=False)
dept_cnt.plot(kind="bar", ax=ax2, color="#DB4437")
ax2.set_title("各院系参赛总人数", fontsize=14)
ax2.tick_params(axis='x', rotation=30)

# 3. 田径100米 TOP10 成绩（条形图）
ax3 = axes[1, 0]
run_data = df[df["赛事名称"] == "田径100米"].nsmallest(10, "最好成绩")
ax3.barh(run_data["参赛人员姓名"], run_data["最好成绩"], color="#4285F4")
ax3.set_title("田径100米 成绩TOP10", fontsize=14)
ax3.set_xlabel("成绩（秒）")

# 4. 历年参赛人数趋势（折线图）
ax4 = axes[1, 1]
df["年份"] = pd.to_datetime(df["举办时间"]).dt.year
year_cnt = df.groupby("年份")["参赛人数"].sum()
year_cnt.plot(kind="line", ax=ax4, color="#0F9D58", linewidth=3, marker="o")
ax4.set_title("历年参赛人数趋势", fontsize=14)

plt.tight_layout()
plt.savefig("赛事数据可视化看板.png", dpi=300, bbox_inches="tight")
plt.show()

print("✅ 可视化看板已生成：赛事数据可视化看板.png")