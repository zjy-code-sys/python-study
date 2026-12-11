class Person:
    def get_info(self):
        print("这是一个Person")

class Stu(Person):
    def __init__(self, name):
        self.name = name
    def get_info(self):
        print(f"学生：{self.name}")

class Teacher(Person):
    def __init__(self, name):
        self.name = name
    def get_info(self):
        print(f"老师：{self.name}")

def print_msg(person):
    person.get_info()

# 测试
stu1 = Stu("李四")
tea1 = Teacher("王芳")
print_msg(stu1)
print_msg(tea1)
