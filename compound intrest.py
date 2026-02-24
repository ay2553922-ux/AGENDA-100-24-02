P = float(input())
R = float(input())
T = float(input())

A = P * (1 + R/100) ** T
CI = A - P

print(CI)

#output:
#Enter principal amount: 1000
#Enter rate if intrest: 5
#Enter time in years: 2

#102.5