
"""
Problem: Water Tank Monitoring

Problem Statement:
Identify and display the water tank status based on the
percentage of water available.

Water Level Categories:
0%       : Empty Tank
1%–25%   : Low Water
26%–75%  : Medium Water
76%–99%  : High Water
100%     : Tank Full

Constraints:
0 <= n <= 100

Note:
The water level must be between 0 and 100 (inclusive).
Display only the appropriate tank status.

Sample Input:
0

Sample Output:
Empty Tank

Python Solution:

"""
n=int(input())

if n==0:
  print("Empty Tank")
elif n<=25:
  print("Low Water")
elif n<=75:
  print("Medium Water")
elif n<=99:
  print("High Water")
else:
  print("Tank Full")
