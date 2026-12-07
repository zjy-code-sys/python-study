from functools import reduce

lst = [1,2,3,4,5,6,7,8,9,10]
# map：每个数平方
res_map = list(map(lambda x:x**2, lst))
# filter：保留偶数
res_filter = list(filter(lambda x:x%2==0, lst))
# reduce：求和
res_reduce = reduce(lambda x,y:x+y, lst)

print("map平方：", res_map)
print("filter偶数：", res_filter)
print("reduce求和：", res_reduce)
