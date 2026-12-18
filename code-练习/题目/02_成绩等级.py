"""
题目 2: 三科成绩等级

读入语文, 数学, 英语三科分数, 每科都是整数.

要求:
1. 任一分数不是整数时, 打印 "分数无效" 并结束
2. 任一分数不在 0-100 时, 打印 "分数无效" 并结束
3. 计算平均分
4. 平均分保留 1 位小数后打印
5. 按平均分给出等级:
   - 90 及以上: A
   - 80-89.9: B
   - 60-79.9: C
   - 60 以下: D
6. 平均分 >= 60 打印 "及格", 否则打印 "不及格"

提示:
- 用 int() 转换; 想更稳可以套 try/except
- 平均分 = (a + b + c) / 3
- 先检查范围, 再计算
"""

# 在下面写你的代码
from math import e


try:
   chinese = int(input("语文:"))
   math = int(input("数学:"))
   english = int(input("英语:"))
except ValueError:
   print("分数无效")
else:
   if chinese < 0 or chinese > 100 or math < 0 or math > 100 or english < 0 or english > 100:
      print("分数无效")
   else:
      avg = (chinese + math + english) / 3
      print(f"平均分:{avg:.1f}")
      if avg >=90:
         print("等级:A")
      elif avg >= 80:
         print("等级:B")
      elif avg >= 60:
         print("等级:C")
      else:
         print("等级:D")
      if avg >= 60:
         print("及格")
      else:
         print("不及格")

# 示例 1:
# 语文: 86
# 数学: 90
# 英语: 78
# 平均分: 84.7
# 等级: B
# 结果: 及格
#
# 示例 2:
# 语文: 90
# 数学: 120
# 英语: 80
# 分数无效
