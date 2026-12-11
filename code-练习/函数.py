import random
import re

def guess_game():
    """猜数字小游戏：程序随机生成1~100的数字，你来猜"""
    secret = random.randint(1, 100)
    print("🎮 猜数字游戏开始！数字范围 1 - 100")
    while True:
        try:
            num = int(input("请输入你猜的数字："))
            if num < secret:
                print("太小啦，再大一点！")
            elif num > secret:
                print("太大啦，小一点试试！")
            else:
                print("🎉 恭喜你猜对了！")
                break
        except ValueError:
            print("❌ 请输入合法数字！")

# 调用启动游戏
#guess_game()

#计算圆的面积
def cicle_list(r):
    area = 3.14 * r * r
    return area

c_area = cicle_list(10)

print(c_area)