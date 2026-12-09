student ={
    "name" : "riyad",
     "age" : 18,
     "country" : "bangladesh",
     "region"  : "islam"
}

for key in student.keys():
    print(key)
for value in student.values():
    print(value)
    
for key ,value in student.items():
    print(key ,value)
    

print(sorted(student.items()))