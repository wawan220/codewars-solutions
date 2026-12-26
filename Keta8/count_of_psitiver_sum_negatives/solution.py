def count_positives_sum_negatives(arr):
    
    count_pos=0
    sum_neg=0
    
    
    for i in arr:
        if i > 0:
            count_pos += 1
        elif i < 0: 
            sum_neg += i
    if not arr:
        return []

    out=[count_pos,sum_neg]
    return out
    



#----------TEST----------

if __name__=="__main__":
    if count_positives_sum_negatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15])== [10, -65]:
        print("test passed")
    else:
        print(f"test1 failed ")
    
    if count_positives_sum_negatives([0, 2, 3, 0, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14])== [8, -50]:
        print("test passed")
    else:
        print("test2 failed")
    
    if count_positives_sum_negatives([1])== [1,0]:
        print("test passed")
    else:
        print("test3 failed")
    
    if count_positives_sum_negatives([0,0,0,0,0,0,0,0,0])== [0,0]:
        print("test passed")
    else:
        print("test4 failed")
    
    if count_positives_sum_negatives([])== []:
        print("test passed")
    else:
        print("test5 failed")
        