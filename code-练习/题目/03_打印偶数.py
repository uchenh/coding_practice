"""
题目 3: 偶数, 求和, 计数

读入一个正整数 n.

要求:
1. 打印 1 到 n (含 n) 之间的所有偶数, 每个数占一行
2. 再打印这些偶数的和
3. 再打印一共有多少个偶数
4. 若 n < 1, 打印 "n 无效"
5. 若 n 不是整数, 打印 "n 无效"

提示:
- range(1, n + 1)
- 用 % 2 == 0 判断偶数
- 循环里同时累加总和, 并计数
"""

# 在下面写你的代码
from math import e


try:
   n = int(input("n:"))
except ValueError:
   print("n 无效")
else:
    if n < 1:
        print("n 无效")
    else:
        sum = 0
        count = 0
        for i in range(1, n + 1):
            if i % 2 == 0:
                print(i)
                sum += i
                count += 1
        print(f"和:{sum}")
        print(f"个数:{count}")

# 示例 1:
# n: 7
# 2
# 4
# 6
# 和: 12
# 个数: 3
#
# 示例 2:
# n: 1
# 和: 0
# 个数: 0
