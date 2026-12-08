number = [2, 4, 6, 7, 2, 7]
for index, value in enumerate(number):
    #print(index , value)
    if index >=2:
        print(index, value)
s = [x for x in number if x >= 2]
print(s)