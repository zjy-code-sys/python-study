import random
print("====第一题：猜数字游戏====")
ans=random.randint(1,100)
max_times=5
for i in range(max_times):
    g=int(input("输入数字："))
    if g==ans:
        print("猜对了")
        break
    elif g>ans:
        print("猜错了，太大了")
        continue
    elif g<ans:
        print("猜错了，太小了")
        continue
else:print(f"次数已用完，正确答案是{ans}")
print("\n===== 第2题：成绩等级统计 =====")
you = liang = zhong = jige = bujige = 0
score_list = []
while len(score_list) < 10:
    score = int(input("请输入成绩，输入-1结束："))
    if score == -1:
        break
    if 0 <= score <= 100:
        score_list.append(score)
    else:
        print("成绩范围0~100，请重新输入！")

for s in score_list:
    if s >= 90:
        you += 1
    elif s >= 80:
        liang += 1
    elif s >= 70:
        zhong += 1
    elif s >= 60:
        jige += 1
    else:
        bujige += 1
print(f"优：{you}  良：{liang}  中：{zhong}  及格：{jige}  不及格：{bujige}")

print("\n===== 第3题：10000以内自幂数（水仙花数） =====")
for num in range(1, 10000):
    s = str(num)
    n = len(s)
    sum_val = 0
    for ch in s:
        sum_val += int(ch) ** n
    if sum_val == num:
        print(num, end=" ")
print("\n")