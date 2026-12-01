
"""
Problem 16: Room Flooring Calculator

Problem Statement:
Read the length and width of a room as decimal values.
Calculate the area and perimeter of the room and display
both results with exactly two decimal places.

Input Format:
First input: Length of the room (decimal value).
Second input: Width of the room (decimal value).

Output Format:
Print the calculated area with two decimal places.
Print the calculated perimeter with two decimal places.

Constraints:
Not specified.

Sample Input:
Not provided.

Sample Output:
Not provided.

Python Solution:
"""
length=float(input())
breadth=float(input())

area=length*breadth
perimeter=2*(length+breadth)
print(f"{area:.2f}")
print(f"{perimeter:.2f}")
