
"""
Problem: ATM Withdrawal System

Problem Statement:
Validate an ATM withdrawal request and display the remaining
account balance or an appropriate error message.

Withdrawal Conditions:
1. Withdrawal amount must be greater than zero.
2. Withdrawal amount must be a multiple of 100.
3. Account balance must be sufficient.
4. Minimum balance of Rs. 1000 must remain after withdrawal.

Constraints:
balance > 0
withdrawal_amount > 0
withdrawal_amount % 100 == 0
balance - withdrawal_amount >= 1000

Expected Output:
Invalid withdrawal amount
Withdrawal amount must be a multiple of 100
Insufficient balance
Minimum balance of Rs. 1000 must be maintained
Remaining Balance: <amount>

Note:
Check the withdrawal conditions in the given order.
Deduct the amount only if all conditions are satisfied.

Sample Input:
5000
2000

Sample Output:
Remaining Balance: 3000

Python Solution:

"""
a=float(input())
w=int(input())

if w<=0:
  print("Invalid withdrawal amount")
elif w%100 != 0:
  print("Withdrawal amount must be a multiple of 100")
elif w>a:
  print("Insufficient balance")
elif a-w<1000:
  print("Minimum balance of Rs. 1000 must be maintained")
else:
  print(f"Remaining Balance: {a-w:.0f}")
