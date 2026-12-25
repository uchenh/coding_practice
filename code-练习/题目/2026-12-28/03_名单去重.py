"""
题目 3: 名单去重与集合运算

读入两行名单, 名字之间用空格分隔, 例如:
A 组名单: tom alice bob tom
B 组名单: bob carol alice

要求:
1. 用 set 保存两个名单, 重复的名字自动去掉
2. 依次打印:
   A 组人数: 3
   B 组人数: 3
   两组合起来: ['alice', 'bob', 'carol', 'tom']
   两组都有人: ['alice', 'bob']
   只在 A 组: ['tom']
3. 第 3~5 行分别是并集 (|)、交集 (&)、差集 (-)
4. 这些名单要用 sorted() 排好序再打印, 保证输出顺序固定

提示:
- s = set(input("A 组名单: ").split())
- 并集 a | b, 交集 a & b, 差集 a - b
- len(集合) 取人数
- sorted(集合) 返回排好序的列表, 可以直接 print
"""

# 在下面写你的代码

# 示例:
# A 组名单: tom alice bob tom
# B 组名单: bob carol alice
# A 组人数: 3
# B 组人数: 3
# 两组合起来: ['alice', 'bob', 'carol', 'tom']
# 两组都有人: ['alice', 'bob']
# 只在 A 组: ['tom']
