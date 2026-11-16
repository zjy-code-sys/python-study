num=input("输入任意自然数")
total=0
for char in num:
    total+=int(char)

print("各位数之和",total)
s1 = set(input("输入第一组元素，空格分隔：").split())
s2 = set(input("输入第二组元素，空格分隔：").split())
print("交集：", s1 & s2)
print("并集：", s1 | s2)
print("差集(s1-s2)：", s1 - s2)

data = list(map(int, input("输入数字，空格隔开：").split()))
data.sort()
print("排序后：", data)
print("最大值：", max(data))
print("平均值：", sum(data)/len(data))