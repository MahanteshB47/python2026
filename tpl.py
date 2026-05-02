tpl=(1,2,3,4,5)
print(type(tpl))
t=1,2,3
print(type(t))
t=(6,)
print(type(t))

print(tpl.count(5))

print(tpl.index(5))
  
stpl=sorted(tpl,reverse=True)
print(stpl)