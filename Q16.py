#rite a Python program to count the number of characters (character frequency) in a string 
strr=input("enter string")
str1=[]
for ch in strr:
    if ch not in str1:
         print(ch,"=",strr.count(ch))
         str1.append(ch)

   
print(str1)
    