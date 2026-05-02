num=int(input("enter the value for n"))
count=0
if num==0:
    count=1
else:
    if num<0:
        num =-num
    while num>0:
        num=num//10
        count+=1
print("number of digits",count)