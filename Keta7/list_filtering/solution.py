def filter_list(list):
    'return a new list with the strings filtered out'
    new_list=[]
    for i in range(0,len(list)):
        if type(list[i])== int :
            new_list.append(list[i])
    return new_list




#--------------TEST--------------
if __name__=="__main__":
    if filter_list([1, 2, 'a', 'b'])== [1, 2]:
        print("test passed")
    else:
        print("test failed")

    if filter_list([1, 'a', 'b', 0, 15])== [1, 0, 15]:
        print("test passed")
    else:
        print("test failed")
    
    if filter_list([1, 2, 'aasf', '1', '123', 123])== [1, 2, 123]:
        print("test passed")
    else:
        print("test failed")