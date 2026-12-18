class Person:
    def __init__(self, name):
        self.name = name

    def say(self):
        print("Person：我是人")


class Teacher(Person):
    # 重写 say
    def say(self):
        print(f"Teacher：我是老师，名字：{self.name}")


t1 = Teacher("李老师")
t1.say()
