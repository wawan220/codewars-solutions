def bool_to_word(boolean):
    if boolean == True:
        word = "Yes"
    else:
        word="No"
    return word


#---------TEST--------
if __name__=="__main__":
    if bool_to_word(True)== "Yes":
        print("test passed")
    else:
        print("test failed")

    if bool_to_word(False)== "No":
        print("test passed")
    else:
        print("test failed")
        
    