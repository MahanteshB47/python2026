#palindrome or not 


# #n=input("enter the name : ")
# if n==n[::-1]:
#     print(f"{n} is pailndrome")
# else:
#     print(f"{n} is not a palindrome")



# #in a square shape
# num=int(input("enter the number : "))
# for row in range(num):
#     for col in range(num):
#         if row==0 or row==num-1 or col==0 or col==num-1 :
#             print("#",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# print # in decreases
# num=int(input("enter the number :  "))
# for row in range(num):
#     for col in range(num-row):
#         print("#",end=" ")
#     print()


# print numbers in decreas


# num=int(input("enter the number :  "))

# for row in range(num):
#     for col in range(row+1):
#         print(col+1,end=" ")
#     print()


# num=int(input("enter the number :  "))
# mid=num//2
# left,right=mid,mid
# for row in range(num):
#     for col in range(num):
#         if col>=left and col<=right:
#             print("#",end=" ")
#         else:
#             print(" ",end=" ")
#     if row>=mid:
#         left+=1
#         right-=1
#     else:
#         left-=1
#         right+=1
#     print()






# num=int(input("enter the number :  "))
# mid=num//2
# left,right=mid,mid
# for row in range(num):
#     for col in range(num):
#         if col==0 or col==num-1 or (row>=mid and col==row):
#             print("#",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


n=5
mid=n//2
for i in range(n):
    for j in range(n):
        if j==0 or j==n-1 or(i==j and i<=mid) or (i+j==n-1 and i<=mid):
            print("#",end=" ")
        else:
            print(" ",end=" ")
    print()
    
    for i in range(n):
        for j in range(n):
            if j==0 or j==n-1 or i==0 or i==mid :

             print("#",end=" ")
        else:
            print(" ",end=" ")
    print()



    


