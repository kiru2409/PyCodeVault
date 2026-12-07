
"""
Problem: Number Classification

Problem Statement:
Classify the given integer based on its sign and parity.

Conditions:
1. Check whether the number is Positive or Negative.
2. Check whether the number is Even or Odd.
3. If the number is zero, display Zero.

Constraints:
-100000 <= n <= 100000

Note:
Zero is neither positive nor negative.
Zero is considered an even number.

Sample Input:
25

Sample Output:
Positive
Odd

Python Solution:

"""
n=int(input())

if n>0:
  print("Positive")
  if n%2==0:
    print("Even")
  else:
    print("Odd")
elif n<0:
  print("Negative")
  if n%2==0:
    print("Even")
  else:
    print("Odd")
else:
  print("Zero")
  print("Even")
