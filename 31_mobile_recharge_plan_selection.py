
"""
Problem: Mobile Recharge Plan Selection

Problem Statement:
Accept a recharge plan number and display the corresponding
plan price, daily data limit, and validity period.

Recharge Plan Details:
Plan 1 : Rs. 199 | 1 GB/day | 28 days
Plan 2 : Rs. 299 | 2 GB/day | 28 days
Plan 3 : Rs. 499 | 3 GB/day | 56 days

Constraints:
1 <= n <= 3

Note:
Select the plan based on the given plan number.
Display only the details of the selected plan.
For an invalid plan number, display Invalid Plan.

Sample Input:
1

Sample Output:
Plan Price: Rs. 199
Daily Data: 1 GB/day
Validity: 28 days

Python Solution:

"""
n=int(input())

if n==1:
  print("Plan Price: Rs. 199")
  print("Daily Data: 1 GB/day")
  print("Validity: 28 days")
elif n==2:
  print("Plan Price: Rs. 299")
  print("Daily Data: 2 GB/day")
  print("Validity: 28 days")
elif n==3:
  print("Plan Price: Rs. 199")
  print("Daily Data: 3 GB/day")
  print("Validity: 56 days")
else:
  print("Invalid Plan")
