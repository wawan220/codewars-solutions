def greet(language):
    greeting={"english": "Welcome",
             "czech": "Vitejte",
             "danish": "Velkomst",
              "dutch":"Welkom",
              "estonian":"Tere tulemast",
              "finnish":"Tervetuloa",
              "flemish":"Welgekomen",
              "french":"Bienvenue",
              "german":"Willkommen",
              "irish":"Failte",
              "italian":"Benvenuto",
              "latvian":"Gaidits",
              "lithuanian":"Laukiamas",
              "polish":"Witamy",
              "spanish":"Bienvenido",
              "swedish":"Valkommen",
              "welsh":"Valkommen"
             }
    return greeting.get(str(language).lower(), "Welcome")   




#-----------TEST-------------

if __name__=="__main__":
    if greet("english") == "Welcome":
        print("test passed")
    else:
        print("test failed")

    if greet("dutch")== "Welkom":
        print("test passed")
    else:
        print("test failed")
    
    if greet("IP_ADDRESS_INVALID") == "Welcome":
        print("test passed")
    else:
        print("test failed")
    
    if greet("") == "Welcome":
        print("test passed")
    else:
        print("test failed")
    
    if greet(2)== "Welcome":
        print("test passed")
    else:
        print("test failed")
 