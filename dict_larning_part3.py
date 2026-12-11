dict1 = {
    "name " : "riyad",
    "age" : 18,
    "country" : "bangladesh"
}
dict2 ={
    "class" : 11,
    "roll" : 100,
    "section" : "science A"
}
dict1.update(dict2)
print(dict1)
print(dict1 | dict2 )