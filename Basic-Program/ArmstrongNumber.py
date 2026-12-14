n=int(input())
org=n
sum=0
digit=0
temp=n
while temp>0:
  digit+=1
  temp//=10
while(n>0):
  ld=n%10;
  p=1
  for _ in range(digit):
    p*=ld
   
  sum+=p
  n//=10
if sum==org:
  print("Armstrong Number")
else:
  print("Not an Armstrong Number")
