def rental_car_cost(d):
    if d >=7:
        return (d*40)-50
    elif d >=3:
        return (d * 40)-20
    else:
        return d*40
    


#----------TEST----------

if __name__=="__main__":
    if rental_car_cost(1)== 40:
        print("test passed")
    else:
        print("test failed")
    
    if rental_car_cost(4)== 140:
        print("test passed")
    else:
        print("test failed")
    
    if rental_car_cost(7)== 230:
        print("test passed")
    else:
        print("test failed")
    
    if rental_car_cost(8)== 270:
        print("test passed")
    else:
        print("test failed")
    