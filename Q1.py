username=input("Enter a username:");
if username.strip() =="":
    print("Invalid username: This username cannot contain only spaces.")
elif len(username)<5:
    print("Invalid username : The username must contain atleast 5 characters.")
elif username.lower()=="admin":
    print("Invalid username: The username cannot be 'admin'.")
else:
    print("Valid username!")
