
"""
Problem 18: Packaging Calculator

Problem Statement:
A warehouse needs to pack items into boxes that hold
a fixed number of items. Read the total number of items
and the capacity of one box. Calculate the minimum
number of boxes required.

Input Format:
First input: Total number of items.
Second input: Capacity of one box.

Output Format:
Print the minimum number of boxes required.

Constraints:
Box capacity must be greater than zero.

Sample Input:
Not provided.

Sample Output:
Not provided.

Python Solution:
"""
total_item=int(input())
item_of_each_box=int(input())

no_of_needed_boxes=total_item/item_of_each_box
print(f"{no_of_needed_boxes:.0f}")
