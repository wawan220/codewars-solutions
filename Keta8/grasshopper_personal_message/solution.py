def greet(name, owner):
    # Add code here
    return f"Hello boss" if name == owner else f"Hello guest"




#----------TEST----------

if __name__=="__main__":
    if greet("Daniel", "Daniel")== "Hello boss":
        print("test passed")
    else:
        print("test failed")

    if greet("Greg", "Daniel")== "Hello guest":
        print("test passed")
    else:
        print("test failed")
    