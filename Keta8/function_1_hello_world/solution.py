# Write a function `greet` that returns "hello world!"
def greet():
    greeting_text=[{"h":"h",
                    "e":"e",
                    "l":"l",
                    "o":"o",
                    "w":"w",
                    "r":"r",
                    "d":"d",
                    "exk":"!"}]
    greeting= greeting_text[0]["h"] + greeting_text[0]["e"] + greeting_text[0]["l"] + greeting_text[0]["l"] + greeting_text[0]["o"] + " " + greeting_text[0]["w"] + greeting_text[0]["o"] + greeting_text[0]["r"] + greeting_text[0]["l"] + greeting_text[0]["d"] + greeting_text[0]["exk"]
    return f"{greeting}"


#----------TEST----------

if __name__=="__main__":
    if greet()== "hello world!":
        print("test passed")
    else:
        print("test failed")