#Write a Python function to get the largest number, smallest num and sum of all from a list. 

l1=[1,345,242,242,342]
total=0
for i in l1:
    total=total+i

print(total) 
print("maximum number in list ")  
s1=set(l1)
print(max(s1))  

print("maximum number in list ") 
print(min(s1))  