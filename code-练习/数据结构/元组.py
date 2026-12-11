# -*- coding: utf-8 -*-
"""学生成绩统计练习：全程使用元组（嵌套元组 + 解包 + 切片）完成三道小题。"""

# 嵌套元组：每个元素是 (学号, 姓名, 科目1, 科目2, 科目3)
students = (
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周铁", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遁天", 66, 59, 72),
)

# 1. 计算每个学生的总分、各科平均分，然后一并输出出来。
print("=" * 50)
print("1. 每个学生的总分与平均分")
print("=" * 50)
for stu in students:
    sid, name = stu[0], stu[1]          # 元组索引
    scores = stu[2:]                    # 元组切片，取前三科成绩
    total = sum(scores)                 # sum 可直接作用于元组
    avg = total / len(scores)
    print(sid, name, "总分:", total, "平均分:", round(avg, 2))

# 2. 统计各科成绩的最低分、最高分、平均分，并输出。
print()
print("=" * 50)
print("2. 各科成绩的最低分、最高分、平均分")
print("=" * 50)
# zip(*) 做"行列转置"：把按学生组织转成按科目组织，每个科目得到一个元组
for i, subject_scores in enumerate(zip(*(stu[2:] for stu in students)), 1):
    print(f"科目{i}",
          "最低分:", min(subject_scores),
          "最高分:", max(subject_scores),
          "平均分:", round(sum(subject_scores) / len(subject_scores), 2))

# 3. 查找成绩优秀（平均分大于90）的学生，并输出。
print()
print("=" * 50)
print("3. 优秀学生（平均分 > 90）")
print("=" * 50)
# 生成器表达式 + tuple() 构造元组，保持全程不可变
excellent = tuple(
    (stu[0], stu[1], sum(stu[2:]) / len(stu[2:]))
    for stu in students
    if sum(stu[2:]) / len(stu[2:]) > 90
)
for sid, name, avg in excellent:        # 元组解包
    print(sid, name, "平均分:", round(avg, 2))
