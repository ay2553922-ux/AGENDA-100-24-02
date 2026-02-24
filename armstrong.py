num = int(input("Enter a number: "))
original_num = num
n = len(str(num))  # number of digits
sum_digits = 0

while num > 0:
    digit = num % 10
    sum_digits += digit ** n
    num = num // 10

if sum_digits == original_num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
    
    #output:
    #Enter a number: 153
    
    #Armstrong number
    
    #Enter a number: 123
    
    #Not an Armstrong number