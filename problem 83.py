d = eval(input("Enter dictionary: "))
key = input("Enter key to check: ")

if key in d:
    print("Key exists")
else:
    print("Key does not exist")
    
    #output:
    #{'x':10, 'y':20}
    #x
    #Key exists