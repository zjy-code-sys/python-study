import pdb


def add(a, b):
    # 错误示范：写成了减号
    return a - b


pdb.set_trace()  # 设置断点，程序运行到此暂停

x = 3
y = 5
print("结果：", add(x, y))
