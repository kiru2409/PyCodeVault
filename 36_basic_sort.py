'''sorting a string and then arrange them in acsending order using ascii value'''

string=input().lower()
li=list(string)
for i in range(0,len(string)):
  for j in range(0,len(string)-i-1):
    if li[j]>li[j+1]:
      li[j],li[j+1]=li[j+1],li[j]
print(li)
