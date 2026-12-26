def say_hello(name):
    return f"Hello, {name}"


if __name__=="__main__":
    if say_hello("Mr. Spock")== "Hello, Mr. Spock":
        print("test passed")
    else:
        print("test failed")
    
    if say_hello("Captain Kirk")== "Hello, Captain Kirk":
        print("test passed")
    else:
        print("test failed")

    if say_hello("Liutenant Uhura")== "Hello, Liutenant Uhura":
        print("test passed")
    else:
        print("test failed")

    if say_hello("Dr. McCoy")== "Hello, Dr. McCoy":
        print("test passed")
    else:
        print("test failed")

    if say_hello("Mr. Scott")== "Hello, Mr. Scott":
        print("test passed")
    else:
        print("test failed")