def decorative_function(function):
    def wrapper_function():
        function()
        function()
    return wrapper_function()
@decorative_function
def say_hello():
    print("hello")

