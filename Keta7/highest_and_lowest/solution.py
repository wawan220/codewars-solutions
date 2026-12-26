def high_and_low(numbers):
    # ...
    numb_arr=list(map(int,numbers.split(" ") ))
    heigh=max(numb_arr)
    low=min(numb_arr)
    return f"{heigh} {low}"

#----------TEST----------

if __name__=="__main__":
    if high_and_low("8 3 -5 42 -1 0 0 -9 4 7 4 -4")== "42 -9":
        print("test passed")
    else:
        print("test failed")

    if high_and_low("1 2 3")== "3 1":
        print("test passed")
    else:
        print("test failed")