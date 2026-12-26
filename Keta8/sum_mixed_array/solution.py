def sum_mix(arr):
    numbers=arr
    summ=0
    
    for i in numbers:
        summ += int(i)
    return summ




#----------TEST----------

if __name__=="__main__":
    if sum_mix([9, 3, "7", "3"])== 22:
        print("test passed")
    else:
        print("test failed")

    if sum_mix(["5", "0", 9, 3, 2, 1, "9", 6, 7])== 42:
        print("test passed")
    else:
        print("test failed")
    
    if sum_mix(["3", 6, 6, 0, "5", 8, 5, "6", 2,"0"])== 41:
        print("test passed")
    else:
        print("test failed")
        
    if sum_mix(["1", "5", "8", 8, 9, 9, 2, "3"])== 45:
        print("test passed")
    else:
        print("test failed")
        
    if sum_mix([8, 0, 0, 8, 5, 7, 2, 3, 7, 8, 6, 7])== 61:
        print("test passed")
    else:
        print("test failed")