
"""
Problem 18: Packaging Calculator

Problem Statement:
A warehouse needs to pack items into boxes that hold
a fixed number of items. Read the total number of items
and the capacity of one box. Calculate the minimum
number of boxes required.

Input Format:
First input: Total number of items.
Second input: Capacity of one box.

Output Format:
Print the minimum number of boxes required.

Constraints:
Box capacity must be greater than zero.

Sample Input:
Not provided.

Sample Output:
Not provided.

Python Solution:
"""
total=int(input())
no_of_item=int(input())

no=total//no_of_item

if total/no_of_item != 0:
  no=no+1

print(f"{no:.0f}")
