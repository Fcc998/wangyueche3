import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('ride_data.csv', encoding='utf-8-sig')

print("=" * 60)
print("网约车出行数据分析报告")
print("=" * 60)

print("\n【原始数据概览】")
print(f"总记录数: {len(df)}")
print(f"\n数据前5行:")
print(df.head())

print("\n" + "=" * 60)
print("一、数据处理")
print("=" * 60)

original_count = len(df)
print(f"\n1. 过滤异常记录")
print(f"   过滤前记录数: {original_count}")

df_clean = df[(df['出行时长'] > 2) & (df['出行时长'] < 120)]
filtered_count = len(df_clean)
removed_count = original_count - filtered_count

print(f"   过滤条件: 出行时长 > 2分钟 且 出行时长 < 120分钟")
print(f"   过滤后记录数: {filtered_count}")
print(f"   移除异常记录: {removed_count} 条")

df_clean['出行时间'] = pd.to_datetime(df_clean['出行时间'])
df_clean['小时'] = df_clean['出行时间'].dt.hour

print(f"\n2. 按小时聚合统计")
hourly_stats = df_clean.groupby('小时').agg({
    '订单ID': 'count',
    '车费': 'mean'
}).rename(columns={'订单ID': '订单总量', '车费': '平均车费'})

print("\n   每小时订单总量和平均车费:")
print(hourly_stats.to_string())

print("\n" + "=" * 60)
print("二、统计分析")
print("=" * 60)

total_orders = len(df_clean)

morning_peak = df_clean[(df_clean['小时'] >= 7) & (df_clean['小时'] <= 9)]
evening_peak = df_clean[(df_clean['小时'] >= 17) & (df_clean['小时'] <= 19)]

morning_count = len(morning_peak)
evening_count = len(evening_peak)

morning_ratio = (morning_count / total_orders) * 100
evening_ratio = (evening_count / total_orders) * 100

print(f"\n1. 早晚高峰订单占比")
print(f"   总订单数: {total_orders}")
print(f"   早高峰 (7:00-9:00): {morning_count} 单, 占比: {morning_ratio:.2f}%")
print(f"   晚高峰 (17:00-19:00): {evening_count} 单, 占比: {evening_ratio:.2f}%")
print(f"   高峰时段合计占比: {morning_ratio + evening_ratio:.2f}%")

df_clean['区域对'] = df_clean['起点区域'] + ' → ' + df_clean['终点区域']
route_counts = df_clean['区域对'].value_counts()

print(f"\n2. 热门出行区域对 TOP 3")
print(f"   总区域对数量: {len(route_counts)}")
print("\n   订单量最高的3个区域对:")
for i, (route, count) in enumerate(route_counts.head(3).items(), 1):
    ratio = (count / total_orders) * 100
    print(f"   TOP {i}: {route}")
    print(f"         订单量: {count} 单, 占比: {ratio:.2f}%")

print("\n" + "=" * 60)
print("三、可视化说明")
print("=" * 60)

visualization_text = """
1. 柱状图展示「各小时订单量」的优势：

   ✓ 直观对比：柱状图能清晰地展示24个小时各自的订单数量，便于快速识别高峰和低谷时段
   ✓ 趋势明显：可以直观看出一天中订单量的变化趋势，如早晚高峰的凸起
   ✓ 精确数值：每个柱子的高度直接对应订单数量，便于精确比较不同时段的差异
   ✓ 易于理解：图表形式简单明了，非技术人员也能快速理解数据含义
   ✓ 异常识别：可以轻松发现订单量异常偏高或偏低的时段

2. 热力图展示「区域间出行热度」的优势：

   ✓ 矩阵展示：热力图以矩阵形式展示起点区域（行）和终点区域（列）的组合
   ✓ 密度感知：通过颜色深浅直观反映区域间出行的频繁程度，颜色越深表示出行越热
   ✓ 模式发现：可以快速发现热门出行模式，如哪些区域之间的流动最频繁
   ✓ 对称性分析：便于观察区域间出行的对称性（A→B 和 B→A 的对比）
   ✓ 全局视角：一次性展示所有区域对的出行情况，便于把握整体出行网络结构
   ✓ 异常检测：颜色异常的区域对可以快速识别出特殊的出行需求
"""
print(visualization_text)

print("\n" + "=" * 60)
print("四、生成可视化图表")
print("=" * 60)

fig, axes = plt.subplots(2, 1, figsize=(14, 12))

ax1 = axes[0]
hours = hourly_stats.index
orders = hourly_stats['订单总量']

bars = ax1.bar(hours, orders, color='steelblue', edgecolor='navy', alpha=0.7)

for i, (h, o) in enumerate(zip(hours, orders)):
    if 7 <= h <= 9:
        bars[i].set_color('orange')
        bars[i].set_alpha(0.8)
    elif 17 <= h <= 19:
        bars[i].set_color('red')
        bars[i].set_alpha(0.8)

ax1.set_xlabel('小时', fontsize=12)
ax1.set_ylabel('订单量', fontsize=12)
ax1.set_title('各小时订单量分布（橙色：早高峰，红色：晚高峰）', fontsize=14, fontweight='bold')
ax1.set_xticks(range(24))
ax1.grid(axis='y', alpha=0.3)

ax2 = axes[1]
heatmap_data = pd.crosstab(df_clean['起点区域'], df_clean['终点区域'])

im = ax2.imshow(heatmap_data.values, cmap='YlOrRd', aspect='auto')

ax2.set_xticks(np.arange(len(heatmap_data.columns)))
ax2.set_yticks(np.arange(len(heatmap_data.index)))
ax2.set_xticklabels(heatmap_data.columns)
ax2.set_yticklabels(heatmap_data.index)

plt.setp(ax2.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")

for i in range(len(heatmap_data.index)):
    for j in range(len(heatmap_data.columns)):
        text = ax2.text(j, i, int(heatmap_data.values[i, j]),
                       ha="center", va="center", color="black", fontsize=9)

cbar = ax2.figure.colorbar(im, ax=ax2)
cbar.ax.set_ylabel('订单数量', rotation=-90, va="bottom")

ax2.set_xlabel('终点区域', fontsize=12)
ax2.set_ylabel('起点区域', fontsize=12)
ax2.set_title('区域间出行热度热力图', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('analysis_result.png', dpi=150, bbox_inches='tight')
print("\n✓ 可视化图表已保存至: analysis_result.png")

print("\n" + "=" * 60)
print("分析完成！")
print("=" * 60)
