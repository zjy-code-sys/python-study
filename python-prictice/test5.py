from functools import reduce
sets_list=eval(input("输入集合列表"))
result=reduce(lambda x,y:x.union(y),sets_list)
print("并集",result)

a1=int(input("输入首相"))
q=int(input("输入公比（2~35）"))
n=int(input("输入自然数"))
sum=a1*int('1'*n,q)
print("前n项和=",sum)

s = input("请输入字符串：")
dic = {}
for ch in s:
    if ch in dic:
        dic[ch] += 1
    else:
        dic[ch] = 1

max_char = max(dic, key=dic.get)
max_cnt = dic[max_char]
print(f"出现最多的字符：{max_char}，次数：{max_cnt}")


s = input("输入任意长字符串：")
freq = {}
for c in s:
    # 只统计字母和数字
    if c.isalnum():
        if c in freq:
            freq[c] += 1
        else:
            freq[c] = 1
print("字母数字频次字典：", freq)



