m1 = float(input("Mathematics :"))
m2 = float(input("Science :"))
m3 = float(input("EVS :"))
m4 = float(input("Social :"))
m5 = float(input("English :"))

print("\nMarks in each subject:")
print("Mathematics:", m1)
print("Science:", m2)
print("EVS:", m3)
print("Social:", m4)
print("English:", m5)

total = m1 + m2 + m3 + m4 + m5
print("\nTotal Marks (out of 500):", total)

percentage = (total / 500) * 100
print("Percentage:", percentage)

if percentage >= 90:
    grade = "A+ (Outstanding)"
elif percentage >= 80:
    grade = "A (Excellent)"
elif percentage >= 70:
    grade = "B (Good)"
elif percentage >= 60:
    grade = "C (Average)"
elif percentage >= 50:
    grade = "D (Pass)"
else:
    grade = "F (Fail)"

print("Grade:", grade)

if m1 >= 40 and m2 >= 40 and m3 >= 40 and m4 >= 40 and m5 >= 40:
    result = "Pass"
else:
    result = "Fail"

print("Result:", result)