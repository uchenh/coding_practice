# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt

# 支持中文显示
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 数据：一周学习时间分配
labels = ['Python 基础', '练习题目', '看教程视频', '复习笔记', '休息']
sizes = [30, 25, 20, 15, 10]
colors = ['#4C72B0', '#DD8452', '#55A868', '#C44E52', '#8172B3']
explode = (0.05, 0, 0, 0, 0)  # 突出显示第一块

fig, ax = plt.subplots(figsize=(8, 6))
ax.pie(sizes, explode=explode, labels=labels, colors=colors,
       autopct='%1.1f%%', startangle=90, shadow=True,
       textprops={'fontsize': 12})
ax.set_title('一周学习时间分配', fontsize=16)
ax.axis('equal')  # 保证饼图是正圆

plt.savefig('饼状统计图.png', dpi=150, bbox_inches='tight')
plt.show()
