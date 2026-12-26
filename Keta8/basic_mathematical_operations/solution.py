def basic_op(operator, value1, value2):
    #your code here
    return eval(f"{value1}{operator}{value2}")




#-------------TEST-----------------------

if __name__=="__main__":
    if basic_op("+", 4, 7) == 11:
        print("test passed")
    else:
        print("test failed")

    if basic_op("-", 15, 18) == -3:
        print("test passed")
    else:
        print("test failed")
    
    if basic_op("*", 5, 5) == 25:
        print("test passed")
    else:
        print("test failed")

    if basic_op("/", 49, 7) == 7:
        print("test passed")
    else:
        print("test failed")