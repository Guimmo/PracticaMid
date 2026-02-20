d = {"yes": "si","no": "no", "one": "uno", "two": "dos", "tree":"arbol"}

print(dir(d))

#get, tell you if the key is in the dictionary
#print(d["carrot"])
print(d.get("carrot","undefined"))
print(d.get("tree","undefined"))
#keys and values gove you the list of keys and avalues
print(d.values())
print(list(d.values()))
print(d.keys())
print(d.items())
print(d.pop("yes"))
print(d)
print(d.setdefault("car", "coche"))
print(d.setdefault("car, automovil"))


# 1.the 2.a 3.and 4.of 5.in
