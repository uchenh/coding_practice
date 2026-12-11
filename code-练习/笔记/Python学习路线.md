# Python 学习路线

> 环境已就绪：Python 3.12.10 + 项目虚拟环境 `.venv`
> 运行方式：`python 文件名.py`（先激活虚拟环境）

## 第一阶段：基础语法（1~2 周）

- [ ] 变量与数据类型：int、float、str、bool
- [ ] 输入输出：`print()`、`input()`、f-string 格式化
- [ ] 运算符：算术、比较、逻辑
- [ ] 条件判断：`if / elif / else`
- [ ] 循环：`for`、`while`、`break`、`continue`
- [ ] 字符串常用方法：切片、split、join、replace

**练习**：写一个猜数字游戏（程序随机出 1~100，玩家猜，提示大了/小了）。

## 第二阶段：数据结构（1~2 周）

- [ ] 列表 list：增删改查、切片、列表推导式
- [ ] 元组 tuple：不可变序列、解包
- [ ] 字典 dict：键值对、遍历、get
- [ ] 集合 set：去重、交并集运算

**练习**：通讯录小程序（字典存姓名和电话，支持增删查改）。

## 第三阶段：函数与模块（1 周）

- [ ] 函数定义、参数（默认参数、*args、**kwargs）、返回值
- [ ] 变量作用域
- [ ] 模块导入：`import`、`from ... import`
- [ ] 常用标准库：`math`、`random`、`datetime`、`os`

**练习**：把猜数字游戏拆成多个函数。

## 第四阶段：文件与异常（1 周）

- [ ] 文件读写：`open`、with 语句
- [ ] 异常处理：`try / except / finally`
- [ ] JSON 文件的读写

**练习**：通讯录数据保存到文件，启动时自动加载。

## 第五阶段：进阶（按需学习）

- [ ] 面向对象：类、对象、继承
- [ ] 第三方库安装：`pip install 库名`
- [ ] 实用方向（选一个深入）：
  - 自动化办公：`openpyxl`（Excel）、`python-docx`（Word）
  - 网络爬虫：`requests`、`BeautifulSoup`
  - 数据分析：`pandas`、`matplotlib`
  - Web 开发：`Flask`、`FastAPI`



## 推荐资源


| 资源                                                       | 说明         |
| -------------------------------------------------------- | ---------- |
| [Python 官方教程](https://docs.python.org/zh-cn/3/tutorial/) | 权威、免费，有中文版 |
| 《Python 编程：从入门到实践》                                       | 零基础首选，项目驱动 |
| 《笨办法学 Python》                                            | 通过大量练习打基础  |
| [廖雪峰 Python 教程](https://liaoxuefeng.com/books/python)    | 中文免费教程     |
| LeetCode / 洛谷                                            | 刷题巩固语法     |




## 学习方法

1. **每学一个知识点，立刻写代码验证**，不要只看不动手
2. 按主题在 `code-练习/` 对应子目录新建 `.py` 文件，例如 `code-练习/基础语法/guess_number.py`
3. 报错不要怕，把错误信息读完，90% 的问题错误信息里都有答案
4. 每天 30 分钟 > 周末突击 5 小时

