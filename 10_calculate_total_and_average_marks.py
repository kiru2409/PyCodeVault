
"""
Problem 10: Calculate Total and Average Marks

Problem Statement:
Write a program that reads the student's name and marks
in five subjects. Calculate and print the total marks
and average marks rounded to two decimal places.

Input Format:
First input: Student's name (string)
Second input: Marks in subject 1 (integer)
Third input: Marks in subject 2 (integer)
Fourth input: Marks in subject 3 (integer)
Fifth input: Marks in subject 4 (integer)
Sixth input: Marks in subject 5 (integer)

Output Format:
First line: Student Name: <name>
Second line: Total Marks: <total>
Third line: Average Marks: <average>

Constraints:
Not specified.

Sample Input:
Venkades
45
78
62
55
80

Sample Output:
Student Name: Venkades
Total Marks: 320
Average Marks: 64.00

Python Solution:
"""
name=input()
sub1=int(input())
sub2=int(input())
sub3=int(input())
sub4=int(input())
sub5=int(input())
print(f"Student Name: {name}")
total=(sub1+sub2+sub3+sub4+sub5)
avg=total/5
print(f"Total Marks: {total}")
print(f"Average Marks: {avg:.2f}")
