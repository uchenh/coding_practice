import sys

# 1. 定义商品对象类
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

# 2. 定义购物车管理系统类
class ShoppingCart:
    def __init__(self):
        # 使用列表存储商品对象
        self.products = []

    # 1. 添加购物车
    def add_product(self):
        name = input("请输入商品名称：")
        try:
            price = float(input("请输入商品价格："))
            quantity = int(input("请输入商品数量："))
            
            # 创建商品对象并添加到列表
            new_product = Product(name, price, quantity)
            self.products.append(new_product)
            print(f"✅ 成功添加商品：【{name}】")
        except ValueError:
            print("❌ 输入错误：价格必须是数字，数量必须是整数，请重新操作！")

    # 2. 修改购物车
    def modify_product(self):
        target_name = input("请输入要修改的商品名称：")
        
        # 遍历查找商品
        for product in self.products:
            if product.name == target_name:
                print(f"找到商品：{product.name}，当前价格：{product.price}，当前数量：{product.quantity}")
                try:
                    new_price = float(input("请输入新的商品价格："))
                    new_quantity = int(input("请输入新的商品数量："))
                    
                    # 更新商品信息
                    product.price = new_price
                    product.quantity = new_quantity
                    print("✅ 商品信息修改成功！")
                    return  # 修改完成后直接结束方法
                except ValueError:
                    print("❌ 输入错误：价格必须是数字，数量必须是整数！")
                    return
                
        print(f"❌ 购物车中没有找到名称为【{target_name}】的商品。")

    # 3. 删除购物车
    def delete_product(self):
        target_name = input("请输入要删除的商品名称：")
        
        for product in self.products:
            if product.name == target_name:
                self.products.remove(product)
                print(f"✅ 商品【{target_name}】已从购物车中删除。")
                return
                
        print(f"❌ 购物车中没有找到名称为【{target_name}】的商品。")

    # 4. 查询购物车
    def query_products(self):
        if not self.products:
            print("🛒 购物车是空的，快去添加商品吧！")
            return
            
        print("\n--- 购物车商品列表 ---")
        for product in self.products:
            # 按照要求的格式输出
            print(f"商品名称：{product.name}，商品价格：{product.price}，商品数量：{product.quantity}")
        print("----------------------")

    # 5. 主菜单与交互逻辑
    def run(self):
        while True:
            print("\n" + "="*30)
            print("     欢迎使用购物车管理系统")
            print("="*30)
            print("1. 添加购物车")
            print("2. 修改购物车")
            print("3. 删除购物车")
            print("4. 查询购物车")
            print("5. 退出购物车")
            print("="*30)
            
            choice = input("请输入您的选择 (1-5)：")
            
            if choice == '1':
                self.add_product()
            elif choice == '2':
                self.modify_product()
            elif choice == '3':
                self.delete_product()
            elif choice == '4':
                self.query_products()
            elif choice == '5':
                print("感谢使用，系统已退出！")
                sys.exit(0) # 退出程序
            else:
                print("❌ 无效的选项，请输入 1-5 之间的数字。")

# 3. 程序入口
if __name__ == "__main__":
    # 实例化购物车系统并启动
    cart = ShoppingCart()
    cart.run()