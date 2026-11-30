s = input("输入原字符串：")
sub = input("要查找的子串：")
if sub in s:
    print(f"首次位置：{s.find(sub)}")
    new_str = input("替换成：")
    print("替换结果：", s.replace(sub, new_str))
else:
    print("未找到")
sep = input("分割符号：")
part = s.split(sep)
print("分割：", part)
join_sep = input("连接符号：")
print("重新连接：", join_sep.join(part))