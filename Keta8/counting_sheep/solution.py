def count_sheeps(sheep):
  # TODO May the force be with you
    count_sheep=0
    for i in range(0,len(sheep)):
        if sheep[i]== True:
            count_sheep+=1
    return count_sheep




#-------------TEST-----------
if __name__=="__main__":

    array1 = [True,  True,  True,  False,
                  True,  True,  True,  True ,
                  True,  False, True,  False,
                  True,  False, False, True ,
                  True,  True,  True,  True ,
                  False, False, True,  True ]


    if count_sheeps(array1)== 17:
        print("test passed")
    else:
        print("test failed")


    array2 = [True,  True,  True,  False,
                  True,  True,  True,  True ,
                  True,  False, False,  False,
                  True,  False, False, True ,
                  True,  False,  True,  True ,
                  False, False, True,  True ]


    if count_sheeps(array2)== 15:
        print("test passed")
    else:
        print("test failed")