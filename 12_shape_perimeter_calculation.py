
"""
Problem 12: Shape Perimeter Calculation Program

Problem Statement:
Write a program to calculate the perimeter of four different
shapes: Square, Rectangle, Circle and Triangle.

Formulas:
Square: 4 * a
Rectangle: 2 * (l + w)
Circle: 2 * 3.14 * r
Triangle: side1 + side2 + base

Input Format:
First input: Side of square (integer)
Second input: Length of rectangle (integer)
Third input: Width of rectangle (integer)
Fourth input: Radius of circle (integer)
Fifth input: Side1 of triangle (integer)
Sixth input: Side2 of triangle (integer)
Seventh input: Base of triangle (integer)

Constraints:
Not specified.

Output Format:
Print only the perimeter values, each on a new line,
in the following order:
Square
Rectangle
Circle
Triangle

Sample Input:
9
8
7
6
5
4
3

Sample Output:
36
30
37.68
12

Python Solution:
"""
side=int(input())
length=int(input())
width=int(input())
radius=int(input())
side1=int(input())
side2=int(input())
base=int(input())
square=4*side
rectangle=2*(length + width)
circle=2*3.14*radius
triangle=side1+base+side2
print(square)
print(rectangle)
print(f"{circle:.2f}")
print(triangle)
