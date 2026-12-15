def fact(a):
    if a<=1:
        return 1
    r=1
    for i in range(2, a+1):
        r*=i
    return r
a=int(input())
res=fact(a)
print(res)
