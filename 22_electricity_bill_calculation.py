"""
Problem: Electricity Bill Calculation

Problem Statement:
Calculate the total electricity bill based on the units consumed
using slab-wise calculation.

Billing Rates:
First 100 units       : Rs. 2 per unit
Next 101–200 units    : Rs. 3 per unit
Next 201–300 units    : Rs. 5 per unit
Above 300 units      : Rs. 7 per unit

Constraints:
units >= 0
Units must be an integer.

Note:
Apply each rate only to the units within its range.
Display the final bill without additional messages.

Sample Input:
250

Sample Output:
Electricity Bill: Rs. 750

Python Solution:

"""

a=int(input())
if a<=100:
  b=a*2
  print(f"Electricity Bill: Rs. {b}")
elif a>=101 and a<=200:
  b = (100 * 2) + (a - 100) * 3
  print(f"Electricity Bill: Rs. {b}")
elif a>=201 and a<=300:
  b = (100 * 2) + (100 * 3) + (a - 200) * 5
  print(f"Electricity Bill: Rs. {b}")
elif a>=300:
  b = (100 * 2) + (100 * 3) + (100 * 5) + (a - 300) * 7
  print(f"Electricity Bill: Rs. {b}")
