str=input('Enter String: ')
count=0
for i in str.lower():
    if i in 'aeiou':
    # if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
        count+=1
print("No.of Vowels: ",count)
