class Book:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def __str__(self):
        return f"书名：{self.title}，价格：{self.price} 元"


b = Book("Python入门", 39)
print(b)
