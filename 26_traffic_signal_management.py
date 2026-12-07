
"""
Problem: Traffic Signal Management

Problem Statement:
Display the appropriate instruction based on the given
traffic signal color.

Traffic Signal Instructions:
Red    : Stop
Yellow : Get Ready
Green  : Go
Other  : Invalid signal

Constraints:
Input must be a string.
Signal color must be Red, Yellow or Green.

Note:
Compare the input using case-sensitive matching.
Display only the appropriate output message.

Sample Input 1:
Red

Sample Output 1:
Stop

Sample Input 2:
green

Sample Output 2:
Invalid signal

Python Solution:

"""

sig=input()

if sig=="Red":
  print("Stop")
elif sig=="Yellow":
  print("Get Ready")
elif sig=="Green":
  print("Go")
else:
  print("Invalid signal")
