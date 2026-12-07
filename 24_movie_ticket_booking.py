
"""
Problem: Movie Ticket Booking

Problem Statement:
Calculate the discount amount and final ticket price based
on the customer's age.

Discount Percentages:
Below 12 years     : 50%
12–25 years        : 20%
26–59 years        : No discount
60 years and above : 30%

Constraints:
age >= 0
ticket_price > 0

Note:
Calculate the discount percentage based on age.
Subtract the discount amount from the original ticket price.
Display amounts without additional messages.

Sample Input 1:
20
500

Sample Output 1:
Discount: Rs. 100.0
Final Ticket Price: Rs. 400.0

Sample Input 2:
30
600

Sample Output 2:
Discount: Rs. 0.0
Final Ticket Price: Rs. 600.0

Python Solution:

"""

a=int(input())
p=float(input())

if a<12:
  dis=p*0.5
  price=p-dis
elif a<26:
  dis=p*0.20
  price=p-dis
elif a<60:
  dis=0.0
  price=p-dis
else:
  dis=p*0.3
  price=p-dis

print(f"Discount: Rs. {dis:.1f}")
print(f"Final Ticket Price: Rs. {price:.1f}")
