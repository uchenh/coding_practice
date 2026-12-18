"""
题目 4: 单词个数和最长单词

读入一句话. 单词之间用空格分开. 两端或单词之间可能有多余空格.

要求:
1. 去掉两端多余空格
2. 按空格切开成单词列表
3. 打印单词个数
4. 打印最长单词 (若并列最长, 打印先出现的那个)
5. 若没有单词, 打印:
   单词数: 0
   最长单词: (无)

提示:
- s.strip().split() 已经能去掉多余空格
- 遍历列表, 记住当前最长单词
- 用 len(word) 比较长度
"""

# 在下面写你的代码
s = input("请输入一句话: ")
words = s.strip().split()
print(f"单词数: {len(words)}")
if not words:
   print("单词数: 0")
else:
   longest_word = words[0]
   for i in words:
      if len(i) > len(longest_word):
         longest_word = i
   print(f"最长单词: {longest_word}")

# 示例 1:
# 请输入一句话:   I love Python
# 单词数: 3
# 最长单词: Python
#
# 示例 2:
# 请输入一句话:
# 单词数: 0
# 最长单词: (无)
