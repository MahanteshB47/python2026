# import arith

# print(arith.sqrt(5))


# a=5
# print(type(a))
# class building:
#     # def staircase()
#     pass

# building1=building()
# print(type(building1))


# class building:
#     # def staircase()
#     pass
# building1=building()
# print(type(building1))





# class computer:
#     def poweron(self):
#         print("computer switched on....")

#     def config(self):
#         print("")

# com1=computer()
# # computer.poweron(com1)
# com1.poweron()




# class computershop:
#     def __init__(self,r,h):
#         self.ram=r
#         self.hdd=h
#     def poweron(self):
#         print("computer switched on...")

#     def config(self):
#         print(f"{self.ram} of ram and {self.hdd} of hdd")

# com1=computershop("8 gb", "500 gb")
# com1.config ()
  

# com2=computershop("32 gb","500 gb")
# com2.config ()




# class student:
#     def __init__(self,n,r,m1,m2,m3):
#         self.name=n
#         self.roll=r
#         self.m1=m1
#         self.m2=m2
#         self.m3=m3

#     def avg(self):
#         print((self.m1+self.m2+self.m3)/3)    

# s1=student("mahantesh",63,32,43,45)
# s2=student("logo",45,34,45,56)
# s1.avg()





# class student:
#     def __init__(self,n,r,m1,m2,m3):
#         self.name=n
#         self.roll=r
#         self.m1=m1
#         self.m2=m2
#         self.m3=m3

#     def avg(self):
#         return((self.m1+self.m2+self.m3)/3)


# count=int(input("enter the number of student :"))
# st_lst=[]
# for i in range(count):
#     name=input("name : ")
#     reg=int(input("reg no: "))
#     m1=int(input("mark1 : "))
#     m2=int(input("mark2 :"))
#     m3=int(input("mark3 : "))
#     st=student(name,reg,m1,m2,m3)
#     st_lst.append(st)


# for stud in st_lst:
#     print(f"{stud.name} :  {stud.avg()}")


 

# lst=[35,24,26,28,27,29]

# for idx,ele in enumerate(lst):
#     print(idx," : ",ele)




# file=open("demo.txt","w")
# file.write("this is my new line")
# file.close()


# file=open("demo.txt","a")
# file.write("\nthis is my new line")
# file.close()


# file=open("demo.txt","r")
# contents=file.read()
# print(contents)
# file.close()



# file=open("demo.txt","r")
# count=1
# for line in file:
#     print(count," : ",line)
#     count+=1
# file.close()


# file=open("demo.txt","r")
# print(file.tell())                           
# contents=file.read(6)
# print(file.tell())
# file.seek(0)
# print(file.tell())
# print(contents)




# words=[]
# with open("demo.txt","r") as f:
#     for line in f.readlines():
#         for word in line.split():
#             words.append(word)

# print(words)



# with open("demo.jpg","rb") as file:
#     content=file.read(500)



#     with open ("demo1.jpg","wb") as file:
#         file.write(content)



# file=open("text.txt","x")
# file.close()



# import os
# os.remove("text.txt","x")


