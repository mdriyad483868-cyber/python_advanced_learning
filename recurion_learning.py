def find_max(num):
# define except frist one value
    if len(num) == 1:
        return num[0]
# define the maximum value by help of base case 
    maximum = find_max(num[1:])
#if codition not fullfil then retun maximum
    if num[0] > maximum :
        return num[0]
    return maximum

num = [90 , 10, 30, 60, 70]
print(find_max(num))

#frist base case then recurisive
#new list > new indexing > call function again