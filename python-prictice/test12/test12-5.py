import csv
from pathlib import Path

FILE = "grade.csv"


def init_file():
    if not Path(FILE).exists():
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["学号", "姓名", "语文", "数学", "英语"])
            w.writerow(["25101", "张三", 85, 92, 78])
            w.writerow(["25102", "李四", 76, 88, 90])
            w.writerow(["25103", "王五", 90, 79, 85])


def load():
    with open(FILE, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(rows):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["学号", "姓名", "语文", "数学", "英语"])
        for r in rows:
            w.writerow([r["学号"], r["姓名"], r["语文"], r["数学"], r["英语"]])


def add_student(rows):
    sid = input("学号：")
    name = input("姓名：")
    chinese = input("语文：")
    math = input("数学：")
    english = input("英语：")
    rows.append({"学号": sid, "姓名": name, "语文": chinese,
                  "数学": math, "英语": english})
    save(rows)
    print("添加成功")


def show_all(rows):
    for r in rows:
        total = int(r["语文"]) + int(r["数学"]) + int(r["英语"])
        print(f"{r['学号']}  {r['姓名']}  总分：{total}")


def avg_score(rows):
    for subj in ["语文", "数学", "英语"]:
        avg = sum(int(r[subj]) for r in rows) / len(rows)
        print(f"{subj}平均分：{avg:.1f}")


def main():
    init_file()
    rows = load()
    while True:
        print("\n1. 查看全部  2. 添加学生  3. 各科平均分  4. 退出")
        choice = input("请选择：")
        if choice == "1":
            show_all(rows)
        elif choice == "2":
            add_student(rows)
            rows = load()
        elif choice == "3":
            avg_score(rows)
        elif choice == "4":
            break
        else:
            print("输入无效")


if __name__ == "__main__":
    main()
