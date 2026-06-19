# login logic
def login(name,password):
    if name=="rutu"and password=="admin":
        return "login successful"
    else:
        return "Invalid credentials"
    
print(login("rutu","admin"))