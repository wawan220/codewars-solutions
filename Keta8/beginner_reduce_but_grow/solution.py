def grow(arr):
    sum=1
    for i in arr:
        sum=sum*i
    return sum



#----------TEST----------

if __name__=="__main__":
    if grow([1, 2, 3])== 6:
        print("test passed")
    else:
        print("test failed")

    if grow([4, 1, 1, 1, 4])== 16:
        print("test passed")
    else:
        print("test failed")
    
    if grow([2, 2, 2, 2, 2, 2])== 64:
        print("test passed")
    else:
        print("test failed")