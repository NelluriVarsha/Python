def sumOfDigits(n):
    n=abs(n)
    sum=0
    while(n>0):
        ld=n%10
        sum+=ld
        n//=10
    return sum
print(sumOfDigits(int(input())))
