def first_non_consecutive(arr):
    non_con=None
    for i in range(0,len(arr)-1):
        if arr[i]+1!=arr[i+1]:
            non_con=arr[i+1]
            break
        
    return non_con




#---------------TEST------------
if __name__=="__main__":
    if first_non_consecutive([1,2,3,4,6,7,8]) == 6:
        print("test passed")
    else:
        print("test failed")
    
    if first_non_consecutive([1,2,3,4,5,6,7,8]) == None:
        print("test passed")
    else:
        print("test failed")
    
    if first_non_consecutive([4,6,7,8,9,11]) == 6:
        print("test passed")
    else:
        print("test failed")
            
    if first_non_consecutive([31,32]) == None:
        print("test passed")
    else:
        print("test failed")
            
    if first_non_consecutive([-3,-2,0,1]) == 0:
        print("test passed")
    else:
        print("test failed")