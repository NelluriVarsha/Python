str=input('Enter String: ')
c=0
for i in str.lower():
    if i.isdigit():
        c+=1     
print("Number of digits: ",c)
