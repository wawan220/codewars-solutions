def likes(names):
    # your code here
    likes_it=["","s"]
    if len(names)== 0:
        likes_it=["no one","s"]
    elif len(names)<2:
        likes_it=[f"{names[0]}","s"]
    elif len(names)==2:
        likes_it=[f"{names[0]} and {names[1]}",""]
    elif len(names)==3:
        likes_it=[f"{names[0]}, {names[1]} and {names[2]}",""]
    else: 
        likes_it=[f"{names[0]}, {names[1]} and {len(names)-2} others",""]
    
    return f"{likes_it[0]} like{likes_it[1]} this" 


#----------TEST----------
if __name__=="__main__":
    if likes([])=="no one likes this":
        print("test passed")
    else:
        print("test failed")
    
    if likes(["Peter"])=="Peter likes this":
        print("test passed")
    else:
        print("test failed")
    
    
    if likes(["Jacob", "Alex"])=="Jacob and Alex like this":
        print("test passed")
    else:
        print("test failed")
    
    if likes(["Max", "John", "Mark"])=="Max, John and Mark like this":
        print("test passed")
    else:
        print("test failed")
        
    if likes(["Alex", "Jacob", "Mark", "Max"])=="Alex, Jacob and 2 others like this":
        print("test passed")
    else:
        print("test failed")