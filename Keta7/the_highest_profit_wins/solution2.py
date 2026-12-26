def min_max(lst):
    low_high=[]
    
    low_high.append(min(lst))
    low_high.append(max(lst))
    
    return low_high



#--------TEST----------
if __name__=="__main__":
    if min_max([1,2,3,4,5])== [1, 5]:
        print("test passed")
    else:
        print("test failed")
    
    if min_max([2334454,5])== [5, 2334454]:
        print("test passed")
    else:
        print("test failed")