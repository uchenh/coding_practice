"""
题目 5: 简易待办清单
只在内存里操作. 用列表保存待办事项.
菜单 (循环显示, 直到退出):
1. 添加事项
2. 查看清单
3. 退出
要求:
1. 用空列表开始: todos = []
2. 用 while True 做菜单循环
3. 选 1: 读入事项内容, 用 append 加进列表, 打印 "已添加: xxx"
4. 选 2: 如果列表为空, 打印 "清单为空"
   否则按序号打印, 从 1 开始, 例如:
   1. 写作业
   2. 跑步
5. 选 3: 打印 "再见" 并结束循环
6. 其他选项: 打印 "请重新选择"
提示:
- todos.append(text)
- for i, text in enumerate(todos, start=1):
- 用 if / elif / else 判断菜单
"""
todos = []
while True:
    print("1. 添加事项")
    print("2. 查看清单")
    print("3. 退出")
    choice = int(input("请选择: "))
    if choice == 1:
        text = input("事项: ")
        todos.append(text)
        print(f"已添加: {text}")
    elif choice == 2:
        if len(todos) == 0:
            print("清单为空")
        else:
            for i, text in enumerate(todos, start=1):
                print(f"{i}. {text}")
    elif choice == 3:
        print("再见")
        break
    else:
        print("请重新选择")

# 示例 (节选):
# 请选择: 1
# 事项: 写作业
# 已添加: 写作业
#
# 请选择: 2
# 1. 写作业
#
# 请选择: 3
# 再见
