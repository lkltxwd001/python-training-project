# def hello():
#     print("Hello, World!")

def simple_decorator(func):
    def wrapper():
        print("装饰器 调用前")
        func()
        print("装饰器 调用后")
    return wrapper

# hello = simple_decorator(hello)
# hello()
@simple_decorator
def say_hi():
    print("Hi, Python!")

say_hi()