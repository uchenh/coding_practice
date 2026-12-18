"""
题目 5: 简易购物清单

只在内存里操作. 用列表保存商品名称.

菜单 (循环显示, 直到退出):
1. 添加商品
2. 查看清单
3. 退出

要求:
1. 用空列表开始: items = []
2. 用 while True 做菜单循环
3. 选 1: 读入商品名称, 用 append 加进列表, 打印 "已添加: xxx"
4. 选 2: 如果列表为空, 打印 "清单为空"
   否则按序号打印, 从 1 开始, 例如:
   1. 牛奶
   2. 面包
5. 选 3: 打印 "再见" 并结束循环
6. 其他选项: 打印 "请重新选择"

提示:
- items.append(name)
- for i, name in enumerate(items, start=1):
- 用 if / elif / else 判断菜单
"""

# 在下面写你的代码
from os import name
from random import choice

items = []
while True:
   print("1. 添加商品 2. 查看清单 3. 退出")
   choice = input("请选择: ")
   if choice == "1":
      name = input("商品名称: ")
      items.append(name)
      print(f"已添加: {name}")
   elif choice == "2":
      if not items:
         print("清单为空")
      else:
         for i, name in enumerate(items, start=1):
            print(f"{i}. {name}")
   elif choice == "3":
      print("再见")
      break

   else:
      print("请重新选择")

# 示例 (节选):
# 请选择: 1
# 商品名称: 牛奶
# 已添加: 牛奶
#
# 请选择: 2
# 1. 牛奶
#
# 请选择: 3
# 再见
