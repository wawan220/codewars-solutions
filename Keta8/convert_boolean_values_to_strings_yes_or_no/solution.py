def count_by(x, n):
    """
    Return a sequence of numbers counting by `x` `n` times.
    """
    sequence=[]
    ind=1
    while ind <=n:
        seq_ele=x*ind
        sequence.append(seq_ele)
        ind+=1
    return sequence


#----------TEST---------

if __name__=="__main__":
    if count_by(1, 5)== [1, 2, 3, 4, 5]:
        print("test passed")
    else:
        print("test failed")
    
    if count_by(2, 5)== [2, 4, 6, 8, 10]:
        print("test passed")
    else:
        print("test failed")
    
    if count_by(3, 5)== [3, 6, 9, 12, 15]:
        print("test passed")
    else:
        print("test failed")
     
    if count_by(50, 5)== [50, 100, 150, 200, 250]:
        print("test passed")
    else:
        print("test failed")
    
    if count_by(100, 5)== [100, 200, 300, 400, 500]:
        print("test passed")
    else:
        print("test failed")