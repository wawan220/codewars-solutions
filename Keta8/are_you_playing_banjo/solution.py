def are_you_playing_banjo(name):
    name_inp = name.lower()
    
    if name_inp[0] == "r":
        return name+ " plays banjo"
    else:
        return name+" does not play banjo"
    




#----------TEST----------

if __name__=="__main__":
    if are_you_playing_banjo("martin")== "martin does not play banjo":
        print("test passed")
    else:
        print("test failed")

    if are_you_playing_banjo("Rikke")== "Rikke plays banjo":
        print("test passed")
    else:
        print("test failed")
    
    if are_you_playing_banjo("bravo")== "bravo does not play banjo":
        print("test passed")
    else:
        print("test failed")
    
    if are_you_playing_banjo("rolf")== "rolf plays banjo":
        print("test passed")
    else:
        print("test failed")
    
