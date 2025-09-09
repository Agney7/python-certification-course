Fruits=[":Apple","Orange","Berry","kiwi","Mango"]

print(Fruits)
print(Fruits[0])
print(Fruits[1:3])
Fruits.append("Banana")
Fruits.append("Grapes")
print(Fruits)
Fruits.append("Rambuttan")
if "Apple" in Fruits:
        print("Apple is in the list Fruits")
else:
        print("Apple is not in the list Fruits") 
Fruits.remove("kiwi")
print(Fruits)

Fruits=["Apple","Orange","Berry","kiwi"]
print(Fruits)
print(Fruits[0])
print(Fruits[1:3])
Fruits.append("Banana")
Fruits.append("Grapes")
Fruits.append("Rambuttan")
print(Fruits)
if "Apple" in Fruits:
        print("Apple is in the list Fruits")
else:
        print("Apple is not in the list Fruits") 
Fruits.remove("kiwi")
print(Fruits)

for i in Fruits:
        print(i)     