#filter
# def is_even(num):
#     if num % 2 == 0:
#         return True
#     else:
#         return False
# l = [2,4,5,67,88,11,10]
# print(list(filter(is_even,l)))

# nums = [2,4,5,67,88,11,10]
# print(list(filter(lambda num:num % 2 == 0,nums)))
# print(list(filter(lambda num:num % 2 == 0,[2,4,5,67,88,11,10])))

# words = ["hi","hello","cat","python","go"]
# longwords = list(filter(lambda w:len(w)>3,words))
# print(longwords)

# mobiles = [
#     {'name':'iphone','price':80000},
#     {'name':'oneplus','price':40000},
#     {'name':'Redme','price':45000},
#     {'name':'Samsung','price':20000},

# ]

# res = list(filter(lambda x:x['price']>30000,mobiles))
# print(res)

#map()
# def square(num):
#     return num+num
# l = [23,4,6,7,2,9]
# print(list(map(square,l)))

# print(list(map(lambda n:n+n,[2,4,6,7])))
# n=[5,10,15,20]
# res = list(map(lambda x:x+10,n))
# print(res)

# a = [1,2,3]
# b = [4,5,6]
# res = list(map(lambda x,y:x+y,a,b))
# print(res)

# names = ["ram","ravi","anu"]
# res = map(lambda x:x.upper(),names)
# print(list(res))

# words = ["pen","pencil","book","eraser"]
# res = map(len,words)
# print(list(res))

# numbers = [10,20,30]
# res = map(str,numbers)
# print(list(res))

#reduce()
from functools import reduce
# list = [1,2,3,4,5]
# res = reduce(lambda a,b:a+b,list)
#print(res)

# res = reduce(lambda a,b:a+b,list,5)
# print(res)
# list = [2,3,4]
# res = reduce(lambda a,b:a*b,list,2)
# print(res)

# list = [10,25,8,40]
# res = reduce(lambda a,b:a if a>b else b,list)
# print(res)

# words = ["python","is","easy"]
# res = reduce(lambda a,b :a+" " + b,words,"learning")
# print(res)

# words = ["pen","book","pencil"]
# res = reduce(lambda x,y :x+y,map(len,words))
# print(res)

words = ["pen","book","pencil","eraser"]
res = reduce(lambda x,y :x if len(x) > len(y) else y,words)
print(res)




