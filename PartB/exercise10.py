#task10
a = ["x", "y"] 
b = a
c = a.copy()
b.append("z")
print(b)
print(a,b,c)
#a changed because a and b are same
# so if we do some changing in b then a will automatically change