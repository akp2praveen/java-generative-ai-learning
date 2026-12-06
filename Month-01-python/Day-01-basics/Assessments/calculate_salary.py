print("     *****Salary Slip*****")
print("        -------------------")

basic_salary = float(input("Enter your basic salary: "))
hra = basic_salary * 0.1
bonus = basic_salary * (2%3)
special_allowance = basic_salary * (2%5)
total_salary = basic_salary + hra + bonus + special_allowance

print("Basic Salary:", basic_salary)
print("HRA (10%):", hra)  
print(("Bonus :", bonus))
print("Special Allowance :", special_allowance)
print("Total Salary:", total_salary)