def repeat_str(repeat, string):
    
    result=""
    if repeat < 0:
        return ""
    else:
        for s in range(repeat):
            result += string
    return result




#----------TEST----------

if __name__=="__main__":
    if repeat_str(4, "a")== "aaaa":
        print("test passed")
    else:
        print("test failed")
    
    if repeat_str(3, "hello ")== "hello hello hello ":
        print("test passed")
    else:
        print("test failed")
    
    if repeat_str(2, "abc")== "abcabc":
        print("test passed")
    else:
        print("test failed")
    
    if repeat_str(0, "")== "":
        print("test passed")
    else:
        print("test failed")
    
    if repeat_str(0, "I")== "":
        print("test passed")
    else:
        print("test failed")
    
    if repeat_str(5, "")== "":
        print("test passed")
    else:
        print("test failed")
    
    if repeat_str(6, "I")== "IIIIII":
        print("test passed")
    else:
        print("test failed")
    
    if repeat_str(5, "Hello")== "HelloHelloHelloHelloHello":
        print("test passed")
    else:
        print("test failed")