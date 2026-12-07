
"""
Problem: Insurance Eligibility

Problem Statement:
Check whether a customer is eligible for an insurance policy
and display the applicable premium amount.

Insurance Premium Details:
Below 18 years : Not Eligible
18–30 years    : Rs. 5000
31–45 years    : Rs. 7000
46–60 years    : Rs. 10000
Above 60 years : Not Eligible

Constraints:
0 <= age <= 120

Note:
Select the premium amount based on the customer's age.
Customers below 18 and above 60 are not eligible.

Sample Input:
25

Sample Output:
Premium: Rs. 5000

Python Solution:

"""
age = int(input())

if age < 18 or age > 60:
    print("Not Eligible")
elif age <= 30:
    print("Premium: Rs. 5000")
elif age <= 45:
    print("Premium: Rs. 7000")
else:
    print("Premium: Rs. 10000")
  
