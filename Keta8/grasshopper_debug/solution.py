def weather_info (temp):
    c = convert_to_celsius(temp)
    if (c > 0):
        return (f"{c} is above freezing temperature")
    else:
        return (f"{c} is freezing temperature")
    
def convert_to_celsius (temperature):
    celsius = (temperature - 32 )* (5/9)
    return celsius





#----------TEST----------

if __name__=="__main__":
    if weather_info(50)== "10.0 is above freezing temperature":
        print("test passed")
    else:
        print("test failed")

    if weather_info(23)== "-5.0 is freezing temperature":
        print("test passed")
    else:
        print("test failed")