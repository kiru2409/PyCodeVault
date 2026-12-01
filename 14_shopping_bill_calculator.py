
"""
Problem 14: Shopping Bill Calculator

Problem Statement:
A customer buys two products. Read the prices of both
products and calculate the total bill, higher price
and lower price.

Input Format:
Two product prices.

Output Format:
Print the following:
Total Bill
Higher Price
Lower Price

Constraints:
Not specified.

Sample Input:
Not provided.

Sample Output:
Not provided.

Python Solution:
"""
d1=float(input())
prod2=float(input())

total_amt=prod1+prod2
print(f"Total Bill Amount:{total_amt:.3f}")
print(f"Maximum amount of the Product:{max(prod1,prod2)}")
print(f"Minimum amount of the Product:.{min(prod1,prod2)}")
