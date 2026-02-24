a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
d = float(input("Enter fourth number: "))

if a >= b and a >= c and a >= d:
    print(a)
elif b >= a and b >= c and b >= d:
    print(b)
elif c >= a and c >= b and c >= d:
    print(c)
else:
    print(d)
    
    #output:
    #Enter first number: 10
    #Enter second number: 25
    #Enter thirs number: 15
    #Enter fourth number: 20
    
    #25