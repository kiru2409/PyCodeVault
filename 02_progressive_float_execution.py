
"""
Problem 02: Progressive Float Execution

Problem Statement:
Write a program that reads a floating-point number and prints
successively rounded values, reducing the number of decimal
places by one at each step.

Input Format:
A single floating-point number.

Output Format:
Print each step on a separate line:
1. Rounded to 5 decimal places
2. Rounded to 4 decimal places
3. Rounded to 3 decimal places
4. Rounded to 2 decimal places
5. Rounded to 1 decimal place
6. Integer part only

Constraints:
Not specified.

Sample Input:
34.12345

Sample Output:
34.12345
34.1235
34.123
34.12
34.1
34

Python Solution:
"""
import struct
n=float(input())
n=struct.unpack('f',struct.pack('f',n))[0]
print(f"{n:.5f}")
print(f"{n:.4f}")
print(f"{n:.3f}")
print(f"{n:.2f}")
print(f"{n:.1f}")
print(f"{n:.0f}")
