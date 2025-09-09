student= {
   "name": "Agney",
   "Age" : "22",
   "Rollno":"20",
   "Course": "MCA",
   "Location": "Parambil Bazar"
}
print(student)
student["Age"]=31
print(student)
student["Location"]="Kozhikode"
print(student)
del student["Age"]
print(student)
print(student["name"])
print(student.get("Age"))
print(student["Rollno"])




