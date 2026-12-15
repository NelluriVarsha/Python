def palindrome(n):
    if n<0:
        print("Not a Palindrome")
        return
    org=n
    rev=0
    while(n>0):
        ld=n%10
        rev=rev*10+ld
        n//=10
    if rev==org:
        print("Palindrome")
    else:
        print("Not a Palindrome")
palindrome(int(input()))

