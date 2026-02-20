d = {}
print(d)
print(type(d))
d = {"yes": "si","no": "no", "one": "uno", "two": "dos", "tree":"arbol"}
print(d)
print(len(d))
#indexing
print(d["tree"])
#word = input("I speak Spanish, give me a word to translate")
#print(d[word])
for k in d:
    print(k, d[k])
#same as below!
for k, v in d.items():
    print(k,v)

#I can add more items
d["peacock"] = "pavo real"
print(d)

#i can remove items from the dictionary
del d["one"]
print(d)
d[11] = "once"
print(d)


