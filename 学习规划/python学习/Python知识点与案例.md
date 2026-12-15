# Python 知识点与案例

> 覆盖规划第 1～6 周（基础 → 函数/模块 → 文件/JSON → 面向对象）。进阶方向第 7 周起另选专题。  
> 每节：**先看要点 → 再看案例 → 自己改着跑**。  
> 运行：激活 `.venv` 后，把案例复制成 `.py`，用 `python 文件名.py`。

---

## 0. 怎么学这份文档

1. 一节一节过；第 1～10 节先吃透，再往后。
2. 每个案例至少改 2 处再运行（换数字、换条件、加一行输出）。
3. 学完对应小节，在 `code-练习/` 对应子目录新建自己的练习文件。
4. 卡住超过 20 分钟：把报错全文贴出来（或对照文末「常见报错」）。

---

## 1. 变量与数据类型

### 要点

| 类型 | 例子 | 说明 |
|------|------|------|
| `int` | `3` | 整数 |
| `float` | `3.14` | 小数 |
| `str` | `"hi"` | 字符串，单双引号都行 |
| `bool` | `True` / `False` | 真 / 假 |
| `None` | `None` | 表示「没有值」 |

- 变量名：字母/数字/下划线，不能以数字开头；别用 `list`、`str` 等内置名。
- 查看类型：`type(x)`。

### 案例

```python
name = "小明"
age = 18
height = 1.75
is_student = True

print(name, age, height, is_student)
print(type(age), type(height))
```

**练一练**：再定义一个 `score`，打印 `f"{name} 的分数是 {score}"`。

---

## 2. 输入输出与 f-string

### 要点

- 输出：`print(...)`，多个值用逗号分隔。
- 输入：`input("提示")`，得到的永远是 **字符串**。
- 要算数时先转换：`int(...)` / `float(...)`。
- f-string：`f"姓名：{name}"`。

### 案例

```python
name = input("你的名字：")
age = int(input("你的年龄："))
print(f"你好，{name}，明年你 {age + 1} 岁。")
```

**练一练**：再问一个身高（float），打印 BMI 粗算：`体重kg / 身高m**2`（体重也用 input）。

---

## 3. 运算符

### 要点

| 类别 | 常用 |
|------|------|
| 算术 | `+ - * / // % **`（`//` 整除，`%` 取余，`**` 幂） |
| 比较 | `== != > < >= <=`，结果是 bool |
| 逻辑 | `and` `or` `not` |

### 案例

```python
a, b = 10, 3
print(a + b, a // b, a % b, a ** 2)
print(a > b, a == 10)
print(a > 5 and b < 5)
print(not False)
```

**练一练**：判断一个数能否同时被 2 和 3 整除（用 `%` 和 `and`）。

---

## 4. 条件判断 if

### 要点

```text
if 条件1:
    ...
elif 条件2:
    ...
else:
    ...
```

- 注意缩进（建议 4 个空格）。
- 条件为「真值」就会进分支：非 0、非空字符串/列表等为真。

### 案例：成绩等级

```python
score = int(input("分数："))
if score >= 90:
    level = "A"
elif score >= 80:
    level = "B"
elif score >= 60:
    level = "C"
else:
    level = "D"
print(f"等级：{level}")
```

**练一练**：改成输入年龄，输出「未成年 / 成年 / 退休年龄（>=60）」。

---

## 5. 循环 for / while

### 要点

- `for i in range(n):` → `0` 到 `n-1`
- `for i in range(1, 11):` → `1` 到 `10`
- `range(start, stop, step)`：如 `range(0, 10, 2)` → 0,2,4,6,8
- `while 条件:` 适合「不知道要循环几次」
- `break` 跳出循环；`continue` 跳过本轮剩余语句
- 需要下标时：`for i, x in enumerate(lst, start=1):`

### 案例 A：九九乘法表（片段）

```python
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}*{i}={i*j}", end="\t")
    print()
```

### 案例 B：猜数字骨架

```python
secret = 7
while True:
    guess = int(input("猜 1~10："))
    if guess == secret:
        print("对了！")
        break
    elif guess < secret:
        print("小了")
    else:
        print("大了")
```

**练一练**：把 `secret` 改成 `random.randint(1, 100)`（需 `import random`），做成完整猜数字，保存为 `code-练习/基础语法/guess_number.py`。

---

## 6. 字符串 str

### 要点

- 索引：`s[0]` 第一个，`s[-1]` 最后一个
- 切片：`s[1:4]` 含头不含尾；`s[::-1]` 反转
- 常用：`len(s)`、`s.split()`、`",".join(列表)`、`s.replace("a", "b")`、`s.strip()`
- 字符串不可变：方法返回新字符串，不改原变量（除非重新赋值）

### 案例

```python
s = "  Python,Java,Go  "
s = s.strip()
parts = s.split(",")
print(parts)                 # ['Python', 'Java', 'Go']
print("-".join(parts))       # Python-Java-Go
print(s[0:6], s[::-1])
print("py" in s.lower())
```

**练一练**：输入一句话，统计有多少个单词（按空格 `split` 后看 `len`）。

---

## 7. 列表 list

### 要点

- 有序、可变：`[1, "a", True]`
- 增：`append` / `insert`；删：`pop` / `remove`；改：`lst[i] = ...`
- 切片与字符串类似
- 遍历：`for x in lst:`
- 推导式：`[x * 2 for x in lst if x > 0]`

### 案例：购物清单

```python
cart = ["牛奶", "面包"]
cart.append("鸡蛋")
cart[1] = "全麦面包"
print(cart)

for i, item in enumerate(cart, start=1):
    print(f"{i}. {item}")

prices = [3.5, 8, 6]
total = sum(prices)
print("合计：", total)
```

**练一练**：写一个列表，删掉其中某个商品，再打印长度。

---

## 8. 元组 tuple

### 要点

- 有序、**不可变**：`(1, 2, 3)` 或 `1, 2`
- 适合「一组不该被改的值」，如坐标、函数返回多个值
- 解包：`x, y = (3, 4)`

### 案例

```python
point = (3, 4)
x, y = point
print(x, y)

def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([5, 1, 9, 2])
print(lo, hi)
```

---

## 9. 字典 dict（本阶段重点）

### 要点

- 键值对：`{"name": "小明", "age": 18}`
- 查：`d["name"]` 或 `d.get("name", 默认值)`（推荐 get，避免 KeyError）
- 增改：`d["score"] = 90`；删：`del d["age"]` 或 `d.pop("age")`
- 遍历：`d.keys()` / `d.values()` / `d.items()`

### 案例：简易通讯录（内存版）

```python
contacts = {
    "小明": "13800000001",
    "小红": "13800000002",
}

# 查
name = input("查谁：")
print(contacts.get(name, "没找到"))

# 增 / 改
contacts["小刚"] = "13800000003"

# 遍历
for k, v in contacts.items():
    print(f"{k}: {v}")
```

**练一练**：加菜单（1 增 2 删 3 查 4 列出），做成小程序，放到 `code-练习/数据结构/contacts.py`。

---

## 10. 集合 set

### 要点

- 无序、元素唯一：`{1, 2, 3}`
- 自动去重；支持 `&` 交集、`|` 并集、`-` 差集
- 适合：去重、成员判断（`in` 很快）

### 案例

```python
a = {1, 2, 3, 3, 2}
b = {3, 4, 5}
print(a)          # {1, 2, 3}
print(a & b)      # {3}
print(a | b)      # {1, 2, 3, 4, 5}
print(list(set([1, 1, 2, 2, 3])))  # 列表去重
```

---

## 11. 函数 def（第 3 周）

### 要点

- `def 名(参数):` → `return` 结果；没写 `return` 则返回 `None`
- 默认参数：`def f(x, y=0):`；**默认参数不要用可变对象**（别写 `def f(a=[])`）
- 可变参数：`*args` 收多余位置参数（元组），`**kwargs` 收多余关键字参数（字典）
- 作用域：函数内赋值的是局部变量；只读外面的全局变量可以，改全局要用 `global`（少用）
- 函数要「一件事」，名字用动词短语，如 `calc_total`、`hint`

### 案例 A：基本函数

```python
def clamp(n, low=0, high=100):
    """把 n 限制在 [low, high] 之间"""
    if n < low:
        return low
    if n > high:
        return high
    return n

print(clamp(15, 0, 10))  # 10
print(clamp(-3))         # 0（用了默认 low/high）
```

### 案例 B：\*args / \*\*kwargs

```python
def average(*nums):
    return sum(nums) / len(nums) if nums else 0

print(average(1, 2, 3, 4))  # 2.5

def show_user(name, **extra):
    print("姓名:", name)
    for k, v in extra.items():
        print(f"  {k} = {v}")

show_user("小明", age=18, city="上海")
```

**练一练**：把猜数字里的「判断大小」抽成 `hint(guess, secret)`，返回 `"小了"` / `"大了"` / `"对了"`。

---

## 12. 模块与常用标准库（第 3 周）

### 要点

- `import random` → `random.randint(1, 100)`
- `from datetime import datetime` → 只用其中一部分
- 自己的 `.py` 也可以当模块：`import 文件名`（同目录或已在路径里）
- 常用库：`random`、`math`、`datetime`、`os`、`json`（json 下节详写）

### 案例

```python
import random
import math
from datetime import datetime

print(random.randint(1, 100))
print(math.sqrt(16), math.pi)
print(datetime.now().strftime("%Y-%m-%d %H:%M"))
```

```python
import os

print(os.getcwd())                    # 当前工作目录
print(os.path.exists("data.json"))    # 文件在不在
```

**练一练**：猜数字改用 `random.randint(1, 100)`，并在猜对时打印用了多少次、当前时间。

---

## 13. 异常处理（第 4 周）

### 要点

- `try`：可能出错的代码；`except 错误类型`：怎么处理；`finally`：总会执行（可选）
- 先捕获具体错误（如 `ValueError`），少用裸 `except:`
- 用户输入、文件、网络都是高频出错点

### 案例

```python
while True:
    raw = input("输入整数（q 退出）：")
    if raw.lower() == "q":
        break
    try:
        n = int(raw)
        print("平方 =", n * n)
    except ValueError:
        print("请输入整数！")
```

---

## 14. 文件读写与 JSON（第 4 周）

### 要点

- 推荐：`with open(路径, mode, encoding="utf-8") as f:`（用完自动关）
- 模式：`"r"` 读、`"w"` 写（覆盖）、`"a"` 追加
- 文本：`f.read()` / `f.readlines()` / `f.write(文本)`
- JSON：适合存字典/列表；`json.dump` 写入，`json.load` 读出
- 读文件前用 `os.path.exists` 判断，避免文件不存在直接崩

### 案例 A：读写文本

```python
with open("note.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n第二行\n")

with open("note.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

### 案例 B：通讯录持久化（核心）

```python
import json
import os

PATH = "contacts.json"

def load_contacts():
    if not os.path.exists(PATH):
        return {}
    with open(PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_contacts(data):
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

contacts = load_contacts()
contacts["小明"] = "13800000001"
save_contacts(contacts)
print(load_contacts())
```

**练一练**：给内存版通讯录接上 `load` / `save`，启动加载、退出前保存；放到 `code-练习/数据结构/contacts.py`。

---

## 15. 面向对象 class（第 5～6 周）

### 要点

- **类**是模板，**对象**是按模板造出来的实例
- `__init__`：创建时初始化；`self` 表示「当前这个对象」
- 方法 = 属于对象的函数；属性 = 对象身上的数据
- 继承：`class Child(Parent):`，子类可复用/改写父类行为
- 适合：数据 + 行为绑在一起（购物车、通讯录、游戏角色）

### 案例 A：最小例子

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"我是 {self.name}，{self.age} 岁"

p = Person("小明", 18)
print(p.greet())
```

### 案例 B：简单继承

```python
class Student(Person):
    def __init__(self, name, age, school):
        super().__init__(name, age)
        self.school = school

    def greet(self):
        return f"我是 {self.name}，就读于 {self.school}"

s = Student("小红", 17, "一中")
print(s.greet())
```

### 案例 C：对照仓库购物车思路

```python
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def subtotal(self):
        return self.price * self.quantity

class Cart:
    def __init__(self):
        self.items = []

    def add(self, product):
        self.items.append(product)

    def total(self):
        return sum(p.subtotal() for p in self.items)

cart = Cart()
cart.add(Product("牛奶", 3.5, 2))
print(cart.total())  # 7.0
```

**练一练**：阅读并小改 `code-练习/综合项目/cart.py`；或把通讯录改成 `ContactBook` 类。

---

## 16. 调试小技巧

1. 多 `print` 中间结果：变量名、类型、`len`、关键几步的值。
2. 报错最后一行是类型，上面 Traceback 会标文件和行号——先看那一行。
3. 一次只改一处再运行，容易定位。
4. 输入相关：先写死变量跑通，再换成 `input()`。

---

## 17. 综合小项目建议（按顺序做）

| 顺序 | 项目 | 用到的知识 | 建议路径 |
|------|------|------------|----------|
| 1 | 猜数字 | 循环、分支、random | `code-练习/基础语法/guess_number.py` |
| 2 | 通讯录（内存） | 字典、菜单循环 | `code-练习/数据结构/contacts.py` |
| 3 | 猜数字拆函数 | 函数、模块 | 同上文件重构 |
| 4 | 通讯录存 JSON | 文件、JSON、异常 | 扩展 `contacts.py` |
| 5 | 完善购物车 | 类与对象 | `code-练习/综合项目/cart.py` |

第 7 周起再从规划书四选一深入（数据分析 / 办公自动化 / 爬虫 / Web），本文不展开。

---

## 18. 常见报错速查

| 报错 | 常见原因 |
|------|----------|
| `SyntaxError` | 少冒号、括号不配、中文标点 |
| `IndentationError` | 缩进不齐 |
| `NameError` | 变量名写错或未定义 |
| `TypeError` | 字符串和数字直接运算，忘了 `int()` |
| `KeyError` | 字典键不存在，改用 `.get()` |
| `IndexError` | 列表下标越界 |
| `ValueError` | `int("abc")` 这类转换失败 |
| `FileNotFoundError` | 路径错或文件不存在 |
| `JSONDecodeError` | JSON 文件空了或格式坏了 |
| `AttributeError` | 对象上没有这个属性/方法，检查类与拼写 |

---

## 附：和仓库其他文档的关系

| 文档 | 用途 |
|------|------|
| 本文 `python学习/Python知识点与案例.md` | 学什么、怎么写（主教材，第 1～6 周） |
| `Python学习规划书.md` | 几周学完、验收标准 |
| `学习进度.md` | 学到哪了（Agent 更新） |
| `code-练习/笔记/Python学习路线.md` | 更长线的路线与资源 |
| `code-练习/` 各子目录 | 你自己动手写的代码 |
