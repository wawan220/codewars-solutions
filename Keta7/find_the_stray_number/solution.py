def stray(arr):
    stray_num=0
    for i in range(0,len(arr)-1):
        if arr[i]!=arr[i+1]:
            if i==0 :
                if arr[i] != arr[i+1]:
                    stray_num = arr[i]
                else: stray_num = arr[i+1]
            else:
                if arr[i] != arr[i - 1]:
                    stray_num = arr[i]
                else:
                    stray_num = arr[i + 1]
                
    #print(stray_num)    
    return stray_num




#--------------TEST-----------------------

if __name__=="__main__":
    if stray([1, 1, 1, 1, 1, 1, 2])== 2:
        print("test passed")
    else:
        print("test failed")
    
    if stray([2, 3, 2, 2, 2])== 3:
        print("test passed")
    else:
        print("test failed")
        
    if stray([3, 2, 2, 2, 2])== 3:
        print("test passed")
    else:
        print("test failed")