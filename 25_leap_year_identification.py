
"""
Problem: Leap Year Identification

Problem Statement:
Determine whether a given year is a leap year or not.

Leap Year Conditions:
1. The year is divisible by 400, OR
2. The year is divisible by 4 but not divisible by 100.

Constraints:
year > 0

Note:
Check whether the year is divisible by 400.
Otherwise, check whether it is divisible by 4 but not by 100.
Display only the appropriate result.

Sample Input:
2024

Sample Output:
Leap Year

Python Solution:

"""
year=int(input())

if (year%400==0) or (year%4==0) and (year%100!=0):
  print("Leap Year")
else:
  print("Not a Leap Year")
