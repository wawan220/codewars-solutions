def divisors(n):
    devidable_count=1
    for i in range (1,n):
        if n%i==0:
            devidable_count+=1
    return devidable_count




#--------------TEST------------

if __name__=="__main__":
    if divisors(1)== 1:
        print("test passed")
    else:
        print("test failed")
    
    if divisors(4)== 3:
        print("test passed")
    else:
        print("test failed")
        
    if divisors(5)== 2:
        print("test passed")
    else:
        print("test failed")
           
    if divisors(12)== 6:
        print("test passed")
    else:
        print("test failed")
         
    if divisors(30)== 8:
        print("test passed")
    else:
        print("test failed")

    if divisors(4096)== 13:
        print("test passed")
    else:
        print("test failed")