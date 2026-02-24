weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

bmi = weight / (height ** 2)
print(f"BMI: {bmi:.2f}")

# Determine category
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Obesity")
    
    #output:
    #Enter weight in kg: 70
    #Enter height in meters: 1.75
    
    #BMI: 22.86
    #Normal weight