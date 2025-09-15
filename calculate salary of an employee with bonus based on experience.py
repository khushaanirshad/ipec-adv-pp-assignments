# Program to calculate salary of an employee with bonus based on experience

basic_salary = float(input("Enter basic salary: "))
experience = int(input("Enter years of experience: "))

if experience >= 10:
    bonus = basic_salary * 0.20  # 20% bonus
elif experience >= 5:
    bonus = basic_salary * 0.10  # 10% bonus
else:
    bonus = basic_salary * 0.05  # 5% bonus

total_salary = basic_salary + bonus

print("Bonus:", bonus)
print("Total Salary:", total_salary) 