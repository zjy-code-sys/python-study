def average(scores):
    assert len(scores) > 0, "成绩列表不能为空"
    assert all(0 <= s <= 100 for s in scores), "存在非法成绩"
    return sum(scores) / len(scores)


print(average([85, 90, 78]))
# 下面两行会触发 AssertionError
# print(average([]))
# print(average([120, 90]))
