class Student:
    def __init__(self, sid, name, score):
        self.sid = sid
        self.name = name
        self.score = score

    def show_info(self):
        print(f"学号：{self.sid}，姓名：{self.name}，成绩：{self.score}")

# 测试
s1 = Student("20260101", "张三", 85)
s1.show_info()
