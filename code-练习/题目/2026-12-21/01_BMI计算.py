"""
题目 1: BMI 计算

读入身高 (米) 和体重 (千克), 计算 BMI.
公式: BMI = 体重 / 身高 / 身高

要求:
1. 身高和体重都可以是小数, 用 float() 转换
2. BMI 保留 1 位小数后打印
3. 按 BMI 给出结论:
   - BMI < 18.5: 偏瘦
   - 18.5 <= BMI < 24: 正常
   - BMI >= 24: 偏重
4. 身高或体重不是数字时, 打印 "数字无效"
5. 身高或体重 <= 0 时, 打印 "数字无效"

提示:
- input() 得到的是字符串
- 可用 f"{bmi:.1f}" 保留 1 位小数
- 想更稳可以套 try / except ValueError
"""
try:
   height = float(input("身高(米): "))
   weight = float(input("体重(千克): "))
except ValueError:
   print("数字无效")
   exit()
else:
   if height <= 0 or weight <= 0:
      print("数字无效")
   else:
      bmi = weight / height / height
      print(f"BMI: {bmi:.1f}")
      if bmi < 18.5:
         print("结论:偏瘦")
      elif bmi < 24:
         print("结论:正常")
      else:
         print("结论:偏重")



# 示例 1:
# 身高(米): 1.75
# 体重(千克): 70
# BMI: 22.9
# 结论: 正常
#
# 示例 2:
# 身高(米): 0
# 体重(千克): 70
# 数字无效
