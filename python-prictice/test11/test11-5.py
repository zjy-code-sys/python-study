class StuManager:
    def __init__(self):
        self.stu_list = []

    def add_stu(self, name, score):
        self.stu_list.append({"name": name, "score": score})

    def show_all(self):
        for s in self.stu_list:
            print(f"{s['name']} : {s['score']}")


if __name__ == "__main__":
    mgr = StuManager()
    mgr.add_stu("张三", 88)
    mgr.add_stu("李四", 92)
    mgr.show_all()
