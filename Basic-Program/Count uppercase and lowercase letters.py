str=input('Enter String: ')
uc=0
lc=0
for i in str:
    if i.isalpha():
        if i.isupper():
            uc+=1   
        else:
            lc+=1
print("Number of uppercase: ",uc)
print("Number of lowercase: ",lc) 
