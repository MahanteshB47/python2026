# take value for num1
num1=int(input("enter the num1 :"))
# take value for num2
num2=int(input("enter the num2 :"))
# take value for num3 
num3=int(input("enter the num3 :"))
if num1>num2 and num1>num3:
   largest=num3
elif num2>=num1 and num2>=num3:
    largest=num2
else:
    largest =num3
    print ("the largest number is :",largest)

