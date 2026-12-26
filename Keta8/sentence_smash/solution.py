def smash(words):
    sentence=""
    for i in range(0,len(words)):
        if i != 0:
            sentence+=f" {words[i]}"
        else:
            sentence+= words[i]
    return sentence
    



#---------TEST--------
if __name__=="__main__":
    if smash([])== "":
        print("test passed")
    else:
        print("test failed")
        
    if smash(["hello", "world"])== "hello world":
        print("test passed")
    else:
        print("test failed")
    
    if smash(["hello", "amazing", "world"])== "hello amazing world":
        print("test passed")
    else:
        print("test failed")
    
    if smash(["this", "is", "a", "really", "long", "sentence"])== "this is a really long sentence":
        print("test passed")
    else:
        print("test failed")
    
    if smash([])== "":
        print("test passed")
    else:
        print("test failed")
    
    