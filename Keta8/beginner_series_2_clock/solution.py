def past(h, m, s):
    # Good Luck!
    ms=(h*3600000)+(m*60000)+(s*1000)
    return ms




#------------TEST----------------

if __name__=="__main__":
    if past(0,1,1) == 61000 :
        print("test passed")
    else:
        print("test failed")

    if past(1,1,1) == 3661000 :
        print("test passed")
    else:
        print("test failed")

    if past(0,0,0) == 0 :
        print("test passed")
    else:
        print("test failed")
        
    if past(1,0,1) == 3601000 :
        print("test passed")
    else:
        print("test failed")
            
    if past(1,0,0) == 3600000 :
        print("test passed")
    else:
        print("test failed")
        