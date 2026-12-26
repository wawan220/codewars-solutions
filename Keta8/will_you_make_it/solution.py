def zero_fuel(distance_to_pump, mpg, fuel_left):
    #Happy Coding! ;)
    
    return distance_to_pump/mpg <=fuel_left


#----------TEST----------

if __name__=="__main__":
    if zero_fuel(50, 25, 2)== True:
        print("test passed")
    else:
        print("test failed")
    
    if zero_fuel(100, 50, 1)== False:
        print("test passed")
    else:
        print("test failed")