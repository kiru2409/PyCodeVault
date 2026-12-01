
"""
Problem 03: Sum, Difference, Product, Division and Modulo

Problem Statement:
Given two integers A and B, print their sum, difference,
product, quotient and remainder, each on a new line.

Input Format:
Two integers A and B, where B != 0.

Output Format:
Line 1: A + B
Line 2: A - B
Line 3: A * B
Line 4: Quotient (A / B)
Line 5: Remainder (A % B)

Constraints:
B must not be zero.

Sample Input:
4 5

Sample Output:
9
-1
20
0
4

Python Solution:
"""
a,b = map(int,input().split())
print(a+b)
print(a-b)
print(a*b)
if a<0 or b<0:
  c=abs(a)//abs(b)
  d=abs(a)%abs(b)
  print(c*-1)
  print(d*-1)
else:
  print(a//b)
  print(a%b)
