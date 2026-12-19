str=input('Enter String: ')
v=0
c=0
for i in str.lower():
    if i.isalpha():
        if i in 'aeiou':
        # if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
            v+=1
        else:
            c+=1
print("Vowels: ",v)
print("Consonants: ",c)
