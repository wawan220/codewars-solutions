def double_integer(i):
    return i*2 # Double the integer and return it!



#----------TEST----------

if __name__=="__main__":
    if double_integer(2)== 4:
        print("test passed")
    else:
        print("test failed")

    if double_integer(4)== 8:
        print("test passed")
    else:
        print("test failed")
    
    if double_integer(-10)== -20:
        print("test passed")
    else:
        print("test failed")
    
    if double_integer(0)== 0:
        print("test passed")
    else:
        print("test failed")
    
    if double_integer(100)== 200:
        print("test passed")
    else:
        print("test failed")