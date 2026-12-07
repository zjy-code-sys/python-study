# 递归阶乘
def fact_rec(n):
    if n == 1 or n == 0:
        return 1
    return n * fact_rec(n-1)

print("递归求 6 的阶乘：", fact_rec(6))

# 递归汉诺塔
def hanoi(n, start, mid, end):
    if n == 1:
        print(f"{start} -> {end}")
        return
    hanoi(n-1, start, end, mid)
    print(f"{start} -> {end}")
    hanoi(n-1, mid, start, end)

print("汉诺塔 n=3 移动步骤：")
hanoi(3, "A","B","C")
