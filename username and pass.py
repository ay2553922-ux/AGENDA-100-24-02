username = input().strip()
password = input().strip()

#Example valid candidates
valid_username = "admin"
valid_password = "98765"

if username == valid_username and password == valid_password:
    print("Login successful")
else:
    print("Invalid username or password")
    
    #output
    #Enter username: admin
    #Enter password: 98765
    
    #login successful
    
    #Enter username: user
    #Enter password: 12345
    
    #login unsuccessful
    
    