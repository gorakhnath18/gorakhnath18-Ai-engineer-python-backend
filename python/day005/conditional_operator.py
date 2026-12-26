email = input("Apna email bata: ")
if "@" in email:
    password = input("Apna password bhi bata: ")
    
    if email == "gorakhnath@gmail.com" and password == "1234":
        print("Welcome")
    elif email == "gorakhnath@gmail.com" and password != "1234":
        print("Password incorrect")
        password = input("Password fir se bol: ")
        if password =="1234":
            print("Finally correct")
        else:
            print("Still incorrect")
    else:
        print("Incorrect credentials")
else:
    print("Email galat hai sahi likho: ")