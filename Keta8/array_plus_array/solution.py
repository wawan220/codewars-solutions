def array_plus_array(arr1,arr2):
    arrg1=0
    arrg2=0
    for i in arr1:
        arrg1 += i
        
    for i in arr2:
        arrg2 += i
        
    arrg=arrg1+arrg2
    
    return arrg




#------------------TEST------------
if __name__=="__main__":
    if array_plus_array([1, 2, 3],[4, 5, 6])== 21:
        print("test passed")
    else:
        print("test failed")
    
    if array_plus_array([-1, -2, -3],[-4, -5, -6])== -21:
        print("test passed")
    else:
        print("test failed")
    
    if array_plus_array([0, 0, 0],[4, 5, 6])== 15:
        print("test passed")
    else:
        print("test failed")
    
    if array_plus_array([100, 200, 300],[400, 500, 600])== 2100:
        print("test passed")
    else:
        print("test failed")
    