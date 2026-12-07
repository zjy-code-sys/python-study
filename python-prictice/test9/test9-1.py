# 1.求最大值
def max_num(a,b,c):
    return max(a,b,c)

# 2.素数判断
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

# 3.阶乘
def fact(n):
    res = 1
    for i in range(1,n+1):
        res *= i
    return res

# 4.斐波那契
def fib(n):
    if n <= 0:
        return []
    elif n == 1:
        return [1]
    lst = [1,1]
    for i in range(2,n):
        lst.append(lst[-1]+lst[-2])
    return lst

# 测试
print("最大值：",max_num(12,45,7))
print("7是不是素数：",is_prime(7))
print("5的阶乘：",fact(5))
print("前10项斐波那契：",fib(10))
