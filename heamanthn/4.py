from datetime import date

birth_year = int(input("Enter your birth year: "))
current_year = date.today().year
age = current_year - birth_year
print("Current Age:", age)
print("Age in Months:", age * 12)
print("Age in Days (approx):", age * 365)
print("Age in Hours (approx):", age * 365 * 24)
print("Age in Minutes (approx):", age * 365 * 24 * 60)
print("Years until 100:", 100 - age)
#but for precise age calculation, we need to import date and time from lib.