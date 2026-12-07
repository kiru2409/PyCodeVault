
"""
Problem 19: Online Shopping Discount System

Problem Statement:
An online shopping application provides discounts based
on the total purchase amount.

Discount Conditions:
1. Above 10000: 20% discount.
2. Between 5000 and 10000 (inclusive): 10% discount.
3. Between 2000 and 4999: 5% discount.
4. Below 2000: No discount.

Calculate and display the discount amount and final bill.

Input Format:
A single number representing the total purchase amount.

Output Format:
Display the discount amount.
Display the final bill amount.

Constraints:
Not specified.

Sample Input 1:
12000

Sample Output 1:
Discount Amount: 2400.00
Final Bill: 9600.00

Sample Input 2:
1500

Sample Output 2:
Discount Amount: 0.00
Final Bill: 1500.00

Python Solution:
"""
p=float(input())

if p>10000:
  dis=p*0.2
  bill=p-dis
  print(f"Discount Amount: {dis:.2f}")
  print(f"Final Bill: {bill:.2f}")

elif  p>=5000:
  dis=p*0.1
  bill=p-dis
  print(f"Discount Amount: {dis:.2f}")
  print(f"Final Bill: {bill:.2f}")
  
elif p>=2000:
  dis=p*0.05
  bill=p-dis
  print(f"Discount Amount: {dis:.2f}")
  print(f"Final Bill: {bill:.2f}")

else:
  bill=p
  print(f"Discount Amount: 0.00")
  print(f"Final Bill: {bill:.2f}")


  
