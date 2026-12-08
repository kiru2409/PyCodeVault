'''palindrom without using any in built methods and low time complexity'''

string=input().lower()
start=0
end=len(string)-1
ind=True
while start<+end:
  if string[start]!=string[end]:
    ind=False
    break
  start +=1
  end -=1

if ind:
  print("palindrom")
else:
  print("Not a palindrome")
    
