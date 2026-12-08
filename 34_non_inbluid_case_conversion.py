'''the below program implements how to converet any given string into upper case 
or lower case without using any in built methods '''


string=input()
res=""
for ch in string:
  ascii=ord(ch)
  if asciich >=97 and asciich <=122:
    asciich=asciich-32
    res= res+chr(asciich)
  else:
    res=res+ch

print(res)
