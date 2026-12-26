def add_five(num):
    total = num + 5
    return total




#----------TEST----------

if __name__=="__main__":
    if add_five(5)== 10:
        print("test passed")
    else:
        print("test failed")
    
    if add_five(0)== 5:
        print("test passed")
    else:
        print("test failed")
    
    if add_five(-5)== 0:
        print("test passed")
    else:
        print("test failed")