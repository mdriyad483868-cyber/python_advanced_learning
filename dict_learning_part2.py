num = {
    "a" : 20 ,
    "b" : 30 ,
    "c" : 40 ,
    "d" : 50 ,
    
}

result = dict(
    map(
        lambda item :(item[0] ,item[1]*2), num.items()
    )
)

print(result)

marks = {
    10,
    20,
    49
}

subject ={"p" , "c" , "m"}

# mark =dict.fromkeys(subject ,mark)
# print(mark)

result = dict(zip(subject , marks))
print(result)

print(num.get("a"))
print(num["b"])

# del num["d"]
print(num)

num.setdefault("d", 50)

student = {
    "name" : "riyad",
    "age" : 18,
    "subject" : "math"
}

def student_info(name , age , subject):
    student = {
    name ,
    age,
    subject
    }
    student_info(
                name = student["name"],
                age = student["age"],
                subject = student["subject"]
    )
    
    student_info(**student)
    
number = [10, 20 , 30 , 40 ,60]
print(*number)
student = {
    "name" : "riyad",
    "age" : 18,
    "subject" : "math"
}
def show(name,age):
    print(name , age)
    show(*student)