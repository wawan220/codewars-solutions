def get_grade(s1, s2, s3):
    # Code here
    avg=(s1+s2+s3)/3
    grade=""
    if avg <=100 and avg >=90:
        grade="A"
    elif avg <90 and avg>=80:
        grade="B"
    elif avg<80 and avg>=70:
        grade="C"
    elif avg<70 and avg>=60:
        grade="D"
    else:
        grade="F"
    return grade
    


#----------TEST----------
if __name__=="__main__":
    if get_grade(95, 90, 93)== "A":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(100, 85, 96)== "A":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(92, 93, 94)== "A":
        print("test passed")
    else:
        print("test failed")
        
    if get_grade(100, 100, 100)== "A":
        print("test passed")
    else:
        print("test failed")

#---------------------------------------
        
    if get_grade(70, 70, 100)== "B":
        print("test passed")
    else:
        print("test failed")
       
    if get_grade(82, 85, 87)== "B":
        print("test passed")
    else:
        print("test failed")
       
    if get_grade(84, 79, 85)== "B":
        print("test passed")
    else:
        print("test failed")

#-------------------------------------------
    
    if get_grade(70, 70, 70)== "C":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(75, 70, 79)== "C":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(60, 82, 76)== "C":
        print("test passed")
    else:
        print("test failed")

#------------------------------------------
    
    if get_grade(65, 70, 59)== "D":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(66, 62, 68)== "D":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(58, 62, 70)== "D":
        print("test passed")
    else:
        print("test failed")

#------------------------------------------

    if get_grade(44, 55, 52)== "F":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(48, 55, 52)== "F":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(58, 59, 60)== "F":
        print("test passed")
    else:
        print("test failed")
    
    if get_grade(0, 0, 0)== "F":
        print("test passed")
    else:
        print("test failed")