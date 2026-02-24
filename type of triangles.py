a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

# Check for triangle validity
if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Equilateral triangle")
    elif a == b or b == c or a == c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Not a triangle")
    
    #output:
    #Enter side a: 5
    #Enter side b: 5
    #Enter side c: 5
    
    #Equilateral triangle
    
    #Enter side a: 5
    #Enter side b: 6
    #Enter side c: 7
    
    #Scalene triangle
    
    #Enter side a: 5
    #Enter side b: 5
    #Enter side c: 8
    
    #Isosceles triangle
    
    #Enter side a: 1
    #Enter side b: 2
    #Enter side c: 8
    
    #not a triangle