class Student:
    def __init__(self, name, age, score):
        self.name = name
        self.age = age
        self.score = score

    def show_info(self):
        print(f"姓名：{self.name}，年龄：{self.age}，分数：{self.score}")


s1 = Student("张三", 18, 85)
s1.show_info()
