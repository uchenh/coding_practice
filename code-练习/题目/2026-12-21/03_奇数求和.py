"""
题目 3: 奇数, 求和, 计数

读入一个正整数 n.

要求:
1. 打印 1 到 n (含 n) 之间的所有奇数, 每个数占一行
2. 再打印这些奇数的和
3. 再打印一共有多少个奇数
4. 若 n < 1, 打印 "n 无效"
5. 若 n 不是整数, 打印 "n 无效"

提示:
- range(1, n + 1)
- 用 % 2 == 1 判断奇数
- 循环里同时累加总和, 并计数
"""
try:
    n = int(input("n: "))
except ValueError:
    print("n 无效")
else:
    if n < 1:
        print("n 无效")
    else:
        total = 0
        count = 0
        for i in range(1, n + 1):
            if i % 2 == 1:
                print(i)
                total += i
                count += 1
        print(f"和: {total}")
        print(f"个数: {count}")

# 示例 1:
# n: 7
# 1
# 3
# 5
# 7
# 和: 16
# 个数: 4
#
# 示例 2:
# n: 2
# 1
# 和: 1
# 个数: 1
