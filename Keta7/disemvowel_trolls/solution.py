def disemvowel(string_):

    result = ""
    for char in string_:
        if char not in "aeiouAEIOU":
            result += char
    return f"{result}"



#----------TEST----------

if __name__=="__main__":
    if disemvowel("This website is for losers LOL!")== "Ths wbst s fr lsrs LL!":
        print("test passed")
    else:
        print("test failed")
    
    if disemvowel("No offense but,\nYour writing is among the worst I've ever read")== "N ffns bt,\nYr wrtng s mng th wrst 'v vr rd":
        print("test passed")
    else:
        print("test failed")
    
    if disemvowel("What are you, a communist?")== "Wht r y,  cmmnst?":
        print("test passed")
    else:
        print("test failed")
    