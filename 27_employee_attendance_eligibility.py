
"""
Problem: Employee Attendance Eligibility

Problem Statement:
Calculate the attendance percentage and display the corresponding
attendance status.

Attendance Categories:
95%–100% : Excellent Attendance
85%–94%  : Good Attendance
75%–84%  : Eligible for Examination
Below 75%: Not Eligible

Constraints:
total_working_days > 0
present_days >= 0
present_days <= total_working_days

Note:
Calculate the attendance percentage using present days and
total working days.
Compare the percentage with the given categories.
Display the percentage up to two decimal places.

Sample Input:
100
96

Sample Output:
Attendance Percentage: 96.00%
Excellent Attendance

Python Solution:

"""
tot=int(input())
number=int(input())

attendance=(number/tot)*100

if attendance>=95:
  print(f"Attendance Percentage: {attendance:.2f}%")
  print("Excellent Attendance")
elif attendance>=85:
  print(f"Attendance Percentage: {attendance:.2f}%")
  print("Good Attendance")
elif attendance>=74:
  print(f"Attendance Percentage: {attendance:.2f}%")
  print("Eligible for Examination")
else:
  print(f"Attendance Percentage: {attendance:.2f}%")
  print("Not Eligible")

