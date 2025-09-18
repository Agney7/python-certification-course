A={"Football","Watching movies","reading","Carrom"}
B={"writing","swimming","reading","Football"}
hobbies=A.intersection(B)
print("common hobbies",hobbies)
c_hobbies=A.union(B)
print("All hobbies",c_hobbies)
only_A=A-B
print("hobbies unique for A:",only_A)