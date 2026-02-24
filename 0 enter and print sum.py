total_sum = 0

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total_sum += num

print("Sum of numbers:", total_sum)

#output:
#enter a number (0 to stop): 5
#enter a number (0 to stop): 10
#enter a number (0 to stop): 15
#enter a number (0 to stop): 0

#sum of numbers: 30