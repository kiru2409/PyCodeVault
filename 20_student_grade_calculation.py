
"""
Problem: Student Grade Calculation

Problem Statement:
Calculate the total marks, average marks, and grade of a student
based on marks scored in five subjects.

Grading System:
90–100 : A
80–89  : B
70–79  : C
60–69  : D
50–59  : E
Below 50 : Fail

Constraints:
0 <= mark <= 100
Marks must be provided for all five subjects.
Total marks must be calculated out of 500.

Sample Input 1:
95
92
88
90
85

Sample Output 1:
Total Marks: 450
Average Marks: 90.00
Grade: A

Sample Input 2:
40
45
48
42
35

Sample Output 2:
Total Marks: 210
Average Marks: 42.00
Grade: Fail

Python Solution:

"""


sub1=int(input())
sub2=int(input())
sub3=int(input())
sub4=int(input())
sub5=int(input())
total=sub1+sub2+sub3+sub4+sub5
avg=total/5

print(f"Total Marks: {total}")
print(f"Average Marks: {avg:.2f}")
if avg>=90:
  print("Grade: A")
elif avg>=80:
  print("Grade: B")
elif avg>=70:
  print("Grade: C")
elif avg>=60:
  print("Grade: D")
elif avg>=50:
  print("Grade: E")
else: 
  print("Grade: Fail")
