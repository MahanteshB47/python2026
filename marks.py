# 1. get mark from student
mark=int(input("enter your mark  :"))
# 2.check mark is greater than 35
if mark >= 35:
# 3.print pass 
  print("pass")
#check mark greater than 90
  if mark>=90:
      #print medical
      print("medical")
# check mark greater than 75
  elif mark>=75:
      #print engineering
      print ("engineering")
  
  #print degree
  else:
      print("degree")

# 4. print failed 
else:
    print("failed")   