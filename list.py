lst=[1,2,3,4,5]
print(type(lst))
print(lst[0])
lst.append(4)
print(lst)
lst.insert(2,6)
print(lst)
lst.extend([7,8,9])
print(lst)
print(lst.count(4))
print(lst.index(5))
lst.remove(9)
print(lst)
lst.pop()
print(lst)
lst.pop(3)
print(lst)
lst.remove(4)
print(lst)
lst.clear()
print(lst)
   



lst=[45,78,25,36,96,45,82,53]
lst.sort()
print(lst)
lst.reverse()
print(lst)





lst=[1,2,3,4,5]
nlst=lst.copy()
nlst[0]=6
print(lst)
print(nlst)