# a = 100
# for i in a:
#     print(i)

# l = [10,20,30,40]
# for i in l:
#     print(i)

# #Built-in Iterators
# list = [10,20,30,50]
# print(dir(list))

list = [10,20,30]
# it = list.__iter__()

# it = iter(list)
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())


#custom iterator
# class numbers:
#     def __init__(self,start,stop):
#         self.start = start
#         self.stop = stop

#     def __iter__(self):
#         return self

#     def ___next__(self):
#         if self.start <= self.stop:
#             res = self.start
#             self.start += 1
#             return res
#         else:
#             raise StopIteration
# n= numbers(1,5)
# print(n.___next__())
# print(n.___next__())
# print(n.___next__())
# print(n.___next__())
# print(n.___next__())
# print(n.___next__())

# class OddNumbers:
#     def __init__(self,start,stop):
#         self.start = start
#         self.stop = stop

#     def __iter__(self):
#         return self

#     def ___next__(self):
#         if self.start <= self.stop:
#             val = self.start
#             self.start += 2
#             return val
#         else:
#             raise StopIteration
# obj = OddNumbers(1,10)
# print(obj.___next__())
# print(obj.___next__())
# print(obj.___next__())
# print(obj.___next__())
# print(obj.___next__())
# print(obj.___next__())

# class Squares:
#     def __init__(self,start,stop):
#         self.start = start
#         self.stop = stop

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.start <= self.stop:
#             res = self.start**2
#             self.start +=1
#             return res
#         else:
#             raise StopIteration
# obj = Squares(1,5)
# print(next(obj))
# print(next(obj))
# print(next(obj))
# print(next(obj))
# print(next(obj))
# print(next(obj))



class StringIterator:
    def __init__(self,text,index):
        self.text = text
        self.index = index

    def __iter__(self):
        return self

    def __next__(self):
        if self.index <= len(self.text):
            val = self.text[self.index]
            self.index +=1
            return val
        else:
            raise StopIteration
obj = StringIterator("python",0)
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))


