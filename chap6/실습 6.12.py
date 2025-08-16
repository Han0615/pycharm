# repeat.py
def my_message(msg):
    print("bmkim 메시지" + msg)

def repeat2(func) :
    def wrapper(msg) :
        func(msg)
        func(msg)
    return wrapper

new_func = repeat2(my_message)
new_func("I love you")