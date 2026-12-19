str=input('Enter String: ')
org=str
res=""
for i in str:
    res=i+res
if res==org:
    print("Palindrome")
else:
    print("Not a palindrome")
