import csv

# 写入示例数据
with open("students.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["姓名", "语文", "数学"])
    writer.writerow(["张三", 85, 92])
    writer.writerow(["李四", 76, 88])
    writer.writerow(["王五", 90, 79])

# 读取并统计数学平均分、筛选及格记录
scores = []
with open("students.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        scores.append(row)

math_avg = sum(int(r["数学"]) for r in scores) / len(scores)
print(f"数学平均分：{math_avg:.1f}")

print("数学及格的记录：")
for r in scores:
    if int(r["数学"]) >= 60:
        print(r)
