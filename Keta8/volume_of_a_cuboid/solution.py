def get_volume_of_cuboid(length, width, height):
    # Code goes here...
    vol=length*width*height
    return vol


#-------------TEST-------------------------
if __name__=="__main__":
    if get_volume_of_cuboid(1, 2, 2)== 4:
        print("test passed")
    else:
        print("test failed")
    
    if get_volume_of_cuboid(6.3, 2, 5)== 63:
        print("test passed")
    else:
        print("test failed")