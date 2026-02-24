num = int(input())
sum_digits = 0

while num > 0:
    digit = num % 10
    sum_digits += digit
    num = num // 10

print(sum_digits)

#output:
#Enter a number: 1234

#10