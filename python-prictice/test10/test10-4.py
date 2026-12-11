class Book:
    def __init__(self, title):
        self.title = title
    def __str__(self):
        return f"图书名称：{self.title}"

# 测试
b1 = Book("Python程序设计")
print(b1)
