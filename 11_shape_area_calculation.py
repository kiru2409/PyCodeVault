
"""
Problem 11: Shape Area Calculation

Problem Statement:
Write a program to calculate the area of four different shapes:
Square, Rectangle, Circle and Triangle.

Formulas:
Square: Area = a * a
Rectangle: Area = l * b
Circle: Area = 3.14 * r * r
Triangle: Area = (1/2) * B * h

Input Format:
First input: Side of square (a)
Second input: Length of rectangle (l)
Third input: Breadth of rectangle (b)
Fourth input: Radius of circle (r)
Fifth input: Base of triangle (B)
Sixth input: Height of triangle (h)

Constraints:
No constraints.

Output Format:
Print the area of each shape in the following format:
Area of Square=...
Area of Rectangle=...
Area of Circle=...
Area of Triangle=...

Sample Input:
2
3
2
3
6
5

Sample Output:
Area of Square=4
Area of Rectangle=6
Area of Circle=28.26
Area of Triangle=15

Python Solution:
"""
side=int(input())
length=int(input())
breadth=int(input())
radius=int(input())
base=int(input())
height=int(input())
area=side*side
rectangle=length*breadth
circle=3.14*radius*radius
triangle=0.5*base*height
print(f"Area of Square={area}")
print(f"Area of Rectangle={rectangle}")
print(f"Area of Circle={circle:.2f}")
print(f"Area of Triangle={triangle:.0f}")
