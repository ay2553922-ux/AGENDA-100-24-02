base = int(input("Enter base: "))
exp = int(input("Enter exponent: "))

result = 1

for i in range(exp):
    result *= base

print(result)

#output:
#enter base: 2
#enter exponent: 5
#32