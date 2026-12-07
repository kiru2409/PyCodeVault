
"""
Problem: Parking Fee Calculation

Problem Statement:
Calculate the total parking fee based on the number of
hours a vehicle is parked.

Parking Fee Structure:
First 2 hours    : Rs. 30 per hour
Next 3 hours     : Rs. 50 per hour
Above 5 hours    : Rs. 40 per hour

Constraints:
n > 0

Note:
The first 2 hours are charged at Rs. 30 per hour.
The next 3 hours are charged at Rs. 50 per hour.
Every hour after 5 hours is charged at Rs. 40 per hour.

Sample Input:
2

Sample Output:
Parking Fee: Rs. 60

Python Solution:

"""
n = int(input())

if n <= 2:
    fee = n * 30
elif n <= 5:
    fee = 2 * 30 + (n - 2) * 50
else:
    fee = 2 * 30 + 3 * 50 + (n - 5) * 40

print(f"Parking Fee: Rs. {fee}")
