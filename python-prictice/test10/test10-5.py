class Student:
    def __init__(self, sid, name, score):
        self.sid = sid
        self.name = name
        self.score = score

    def show_info(self):
        print(f"学号：{self.sid}，姓名：{self.name}，成绩：{self.score}")

class ScoreManager:
    def __init__(self):
        self.stu_list = []
    def add_student(self, stu_obj):
        self.stu_list.append(stu_obj)
    def show_all(self):
        for s in self.stu_list:
            s.show_info()

# 测试
s1 = Student("20260101", "张三", 85)
manager = ScoreManager()
manager.add_student(s1)
manager.show_all()
