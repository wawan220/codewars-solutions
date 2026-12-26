def count_sheep(n):
    # your code
    output=""
    if n>0:
        for i in range(n):
            i+=1
            output += f"{i} sheep..."
            
    else:
        output=""
            

    return output



#----------TEST----------

if __name__=="__main__":
    if count_sheep(0)== "":
        print("test passed")
    else:
        print("test failed")

    if count_sheep(1)== "1 sheep...":
        print("test passed")
    else:
        print("test failed")
    
    if count_sheep(2)== "1 sheep...2 sheep...":
        print("test passed")
    else:
        print("test failed")
    
    if count_sheep(3)== "1 sheep...2 sheep...3 sheep...":
        print("test passed")
    else:
        print("test failed")