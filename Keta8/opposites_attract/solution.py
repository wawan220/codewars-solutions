def lovefunc( flower1, flower2 ):
    # ...
    
    return True if (flower1+flower2)%2!=0 else False




#----------TEST---------------
if __name__=="__main__":
    if lovefunc(1,4)== True:
        print("test passed")
    else:
        print("test failed")
    
    if lovefunc(2,2)== False:
        print("test passed")
    else:
        print("test failed")
    
    if lovefunc(0,1)== True:
        print("test passed")
    else:
        print("test failed")
    
    if lovefunc(0,0)== False:
        print("test passed")
    else:
        print("test failed")