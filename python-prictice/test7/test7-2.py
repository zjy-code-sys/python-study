s = input("输入字符串：")
# 严格版（包含符号空格一起判断）
if s == s[::-1]:
    print("是回文")
else:
    print("不是回文")