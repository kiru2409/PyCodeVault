
"""
Problem: Bank Interest Calculation

Problem Statement:
Calculate the annual interest and maturity amount based on
the deposit amount.

Interest Rates:
Above Rs. 5,00,000       : 8%
Rs. 2,00,000–5,00,000    : 6%
Rs. 50,000–1,99,999      : 4%
Below Rs. 50,000         : 2%

Constraints:
deposit_amount > 0

Note:
Select the interest rate based on the deposit amount.
Calculate the annual interest using the selected rate.
Add the interest to the deposit amount to calculate maturity.
Display both amounts up to two decimal places.

Sample Input:
600000

Sample Output:
Annual Interest: Rs. 48000.00
Maturity Amount: Rs. 648000.00

Python Solution:

"""

d=int(input())

if d>500000:
  i=d * 0.08
  a=d+i
elif d>=200000:
  i= d*0.06
  a=d+i
elif d>=50000:
  i= d*0.04
  a=d+i
else:
  i= d*0.02
  a=d+i
  
print(f"Annual Interest: Rs. {i:.2f}")
print(f"Maturity Amount: Rs. {a:.2f}")
