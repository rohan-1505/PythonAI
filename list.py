age=24
has_licensed=False

lists=["alice",25,True,age,has_licensed]
name=lists[0]
age=lists[1]
has_licensed=lists[-1]
lists.append("kaycn")
print(name,age,has_licensed,)
print(lists)
print(lists.index(25))

lists.reverse()
print(lists)