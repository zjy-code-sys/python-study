def log(func):
    def wrapper():
        print("====函数开始执行====")
        func()
        print("====函数执行结束====")
    return wrapper

@log
def hello():
    print("hello python")

hello()
