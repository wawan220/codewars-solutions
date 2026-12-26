def hero(bullets, dragons):
    
    if bullets >= dragons*2:
        return True
    else:
        return False
    return



#----------TEST----------

if __name__=="__main__":
    if hero(10, 5)== True:
        print("test passed")
    else:
        print("test failed")
    
    if hero(7, 4)== False:
        print("test passed")
    else:
        print("test failed")
    
    if hero(4, 5)== False:
        print("test passed")
    else:
        print("test failed")
    
    if hero(100, 40)== True:
        print("test passed")
    else:
        print("test failed")
    
    if hero(1500, 751)== False:
        print("test passed")
    else:
        print("test failed")
    
    if hero(0, 1)== False:
        print("test passed")
    else:
        print("test failed")