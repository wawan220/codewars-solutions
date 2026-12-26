def abbrev_name(name):
    splited_name = name.split(" ")
    initial1=splited_name[0][0].upper()
    initial2=splited_name[1][0].upper()
    
    return f"{initial1}.{initial2}"





#----------TEST----------

if __name__=="__main__":
    if abbrev_name("Sam Harris")== "S.H":
        print("test passed")
    else:
        print("test failed")
    
    if abbrev_name("patrick feenan")== "P.F":
        print("test passed")
    else:
        print("test failed")
    
    if abbrev_name("Evan C")== "E.C":
        print("test passed")
    else:
        print("test failed")
    
    if abbrev_name("P Favuzzi")== "P.F":
        print("test passed")
    else:
        print("test failed")
    
    if abbrev_name("David Mendieta")== "D.M":
        print("test passed")
    else:
        print("test failed")