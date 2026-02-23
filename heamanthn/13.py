count = int(input("How many numbers? "))

total = 0

for i in range(1, count + 1):
    num = float(input("Enter number " + str(i) + ": "))
    
    total = total + num
    
    if i == 1:
        maximum = num
        minimum = num
    else:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

average = total / count

print("\nResults:")
print("Sum:", total)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)