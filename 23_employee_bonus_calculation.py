
"""
Problem: Employee Bonus Calculation

Problem Statement:
Calculate an employee's bonus amount and final salary based
on their years of experience.

Bonus Percentages:
More than 10 years : 20%
6–10 years         : 15%
3–5 years          : 10%
Less than 3 years  : 5%

Constraints:
salary > 0
experience >= 0

Note:
Calculate the bonus based on experience.
Add the bonus amount to the basic salary to get the final salary.
Display amounts without additional messages.

Sample Input:
30000
12

Sample Output:
Bonus: Rs. 6000.0
Final Salary: Rs. 36000.0

Python Solution:

"""
sal=int(input())
exp=int(input())

if exp>10:
  bonus=sal*0.2
  final=sal+bonus
elif exp>=6:
  bonus=sal*0.15
  final=sal+bonus
elif exp>=3:
  bonus=sal*0.1
  final=sal+bonus
else:
  bonus=sal*0.05
  final=sal+bonus

print(f"Bonus: Rs. {bonus:.1f}")
print(f"Final Salary: Rs. {final:.1f}")
