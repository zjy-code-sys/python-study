lstA=list(map(int,input("输入列表A的整数，空格分隔").split()))
lstB=list(map(int,input("输入列表A的整数，空格分隔").split()))
n=min(len(lstA),len(lstB))
res_dict={lstA[i]:lstB[i]for i in range(n)}
print(res_dict)


lst = list(map(int, input("输入整数列表，空格分隔：").split()))
new_lst = sorted(lst, reverse=True)
print(new_lst)


lst = list(map(int, input("输入整数列表，空格分隔：").split()))
product = 1
for num in lst:
    product *= num
print("连乘结果：", product)


p1 = list(map(int, input("输入第一个坐标，2个整数空格分隔：").split()))
p2 = list(map(int, input("输入第二个坐标，2个整数空格分隔：").split()))
d = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
print("曼哈顿距离 =", d)