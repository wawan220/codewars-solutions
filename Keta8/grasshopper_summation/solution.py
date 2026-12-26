def summation(num):
    numb=num
    sum=0
    for i in range(numb):
        i += 1
        sum += i
    return sum # Code here



#----------TEST------------

if __name__=="__main__":
    if summation(1)== 1:
        print("test passed")
    else:
        print("test failed")

    if summation(8)== 36:
        print("test passed")
    else:
        print("test failed")
    
    if summation(22)== 253:
        print("test passed")
    else:
        print("test failed")
    
    if summation(100)== 5050:
        print("test passed")
    else:
        print("test failed")
     
    if summation(213)== 22791:
        print("test passed")
    else:
        print("test failed")
    