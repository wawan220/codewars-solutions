def min_max(lst):
    low=lst[1]
    high=lst[1]
    for i in range(0,len(lst)):
        if lst[i]<low:
            low=lst[i]
        elif lst[i]>high:
            high=lst[i]
    low_high=[low , high]
    return low_high

# wanted to do it without buildin funktions 
# only self written algorythms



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