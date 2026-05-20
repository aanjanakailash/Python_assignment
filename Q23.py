# Write a Python program to get a string made of the first 2 and the last 
# 2 chars from a given a string. If the string length is less than 2, return instead of the empty string. 
strr=input("enter input:")
if len(strr)>2:
    print("empty string")
else:
    print(strr[:2],  ""  ,strr[-2:])    
