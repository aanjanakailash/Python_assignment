# Write a Python program to add 'in' at the end of a given string (length 
#should be at least 3). If the given string already ends with 'ing' then 
#add 'ly' instead if the string length of the given string is less than 3, 
#leave it unchanged. 

str=input("enter string:")
add="in"
add1="ly"
if len(str)>3:
    if str.endswith("ing"):
            print(str+add1)

    else:
        print(str+add)
else:
      print("string inchanged")    

 
    





