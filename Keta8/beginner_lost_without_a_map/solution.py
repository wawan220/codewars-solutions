def maps(a):
    new_array=[]
    
    for i in a:
        new_array.append(i*2)
    return new_array





#----------TEST----------

if __name__=="__main__":
    if maps([1, 2, 3])== [2, 4, 6]:
        print("test passed")
    else:
        print("test failed")

    if maps([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])== [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]:
        print("test passed")
    else:
        print("test failed")
    
    if maps([])== []:
        print("test passed")
    else:
        print("test failed")
    

