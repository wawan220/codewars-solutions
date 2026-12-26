def make_negative( number ):
    result = 0
    if number > 0 :
        result = number*(-1)
        #result = number-(number*2)
    else:
        result = number
    return result




#----------TEST----------

if __name__=="__main__":
    if make_negative(42)== -42:
        print("test passed")
    else:
        print("test failed")
    
    if make_negative(-9)== -9:
        print("test passed")
    else:
        print("test failed")
    
    if make_negative(0)== 0:
        print("test passed")
    else:
        print("test failed")
    