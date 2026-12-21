# 1. 除零异常
try:
    result = 10 / 0
except ZeroDivisionError:
    print("错误：除数不能为 0")

# 2. 类型转换异常
try:
    num = int("abc")
except ValueError:
    print("错误：字符串无法转换为整数")

# 3. 文件不存在异常
try:
    with open("not_exist.txt", "r", encoding="utf-8") as f:
        f.read()
except FileNotFoundError:
    print("错误：文件不存在")
