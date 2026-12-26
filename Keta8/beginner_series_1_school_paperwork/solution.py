def paperwork(n, m):
    # Happy Coding! ^_^
    
    #_________option1____________
    return n*m if n>0 and m>0 else 0
    
    #_________option2____________
    #summ_copie=0
    #if n > 0 and m>0:
    #    summ_copie=n*m
    #else:
    #    summ_copie=0
    #return summ_copie
    
    #_________option3____________
    #summ_copie2=n*m if n>0 and m>0 else 0
    #return summ_copie2
    
    

#----------TEST----------

if __name__=="__main__":
    if paperwork(5,5)== 25:
        print("test passed")
    else:
        print("test failed") 

    if paperwork(1,2)== 2:
        print("test passed")
    else:
        print("test failed")   
    
    if paperwork(-5,5)== 0:
        print("test passed")
    else:
        print("test failed")   
    
    if paperwork(5,-5)== 0:
        print("test passed")
    else:
        print("test failed")   
    
    if paperwork(-5,-5)== 0:
        print("test passed")
    else:
        print("test failed")
    
    if paperwork(5,0)== 0:
        print("test passed")
    else:
        print("test failed")  