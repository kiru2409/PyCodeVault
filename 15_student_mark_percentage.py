
"""
Problem 15: Student Mark Percentage

Problem Statement:
Read the marks obtained and total marks from the user.
Calculate the percentage and print it with exactly
two decimal places.

Input Format:
First input: Marks obtained.
Second input: Total marks.

Output Format:
Print the calculated percentage with exactly
two decimal places.

Constraints:
Total marks must be greater than zero.

Sample Input:
Not provided.

Sample Output:
Not provided.

Python Solution:
"""
sub1=int(input())
sub2=int(input())
sub3=int(input())
max_mark=int(input())

percentage=((sub1+sub2+sub3)/max_mark)*100
print(f"{percentage:.2f}%")
