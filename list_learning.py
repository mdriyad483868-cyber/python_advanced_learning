number = [2, 4, 6, 7, 2, 7]
# for index, value in enumerate(number):
#     print(index , value)
#     if index >=2:
#         print(index, value)
        
        
# print(max(number))
# print(min(number))
# print(any(number))
# print(all(number))
# print(reversed(number))
# for num in reversed(number):
#     print(num)
# print(sorted(number))
# print(type(number))
# a = number.append(9)
# print(number)
# number.insert(3,5)
# print(number)
# number.pop(5)
# print(number)
# result = list(map(lambda x : x ** 2 , number))
# print(result)

name = "python"

result1 = list(map(str.capitalize ,name))
print(result1)

#example of lambda function
multipy = (lambda x , y : x + y)
print(multipy(10 , 20))

#odd or even cheak

cheak = (lambda x : "even" if x % 2 == 0 else "odd")
print(cheak(number))