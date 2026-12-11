# 案例：根据输入的用户名和密码进行系统登录 -- admin/666888 root/547527 zhangsan/123456
username = input("请输入用户名: ")
password = input("请输入密码: ")
if username == "admin" and password == "666888":
    print("登录成功")
elif username == "root" and password == "547527":
    print("登录成功")
elif username == "zhangsan" and password == "123456":
    print("登录成功")
else:
    print("登录失败")
