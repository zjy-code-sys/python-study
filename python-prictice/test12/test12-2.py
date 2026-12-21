import json

data = {
    "姓名": "周婧怡",
    "班级": "大数据251",
    "科目": ["Python", "Linux", "高数"],
    "成绩": {"Python": 90, "Linux": 85}
}

# 保存为 JSON
with open("info.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 读取恢复为 Python 对象
with open("info.json", "r", encoding="utf-8") as f:
    obj = json.load(f)

print(type(obj))
print(obj)
