num=int(input("enter the value for n"))
reverse=0
while num>0:
    digit =num %10
    reverse=reverse*10+digit
    num=num//10
    
print("reverse number",reverse)
