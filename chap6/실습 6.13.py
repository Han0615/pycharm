def reverse(func) :
    def wrapper(msg):
        msg = msg[::-1]
        func(msg)
    return wrapper

@reverse
def my_message(msg):
    print("bmkim 메시지 : " + msg)

my_message("I love you")