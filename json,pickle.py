#json
#1.dumps()
import json
# data = {"name":"king","age":21}
#json_data = json.dumps(data)
# print(json_data,type(json_data))


#2.dump()
# f = open("data.json","w")
# json.dump(data,f)
# f.close()

# #3.loads()
# json_data = '{"name":"king","age":21}'
# python_data = json.loads(json_data)
# print(python_data,type(python_data))

#4.load()
# data = {"name":"king","age":21}
# f = open("data.json","w")
# json.dump(data,f)
# f.close()

# f = open("data.json","r")
# d = json.load(f)
# print(d,type(d))
# f.close()

#Pickle
#1.dumps()
import pickle
data = {"name":"king","age":21}
# byte_data = pickle.dumps(data)
# print(byte_data,type(byte_data))

#2.dump()
# f = open("data.pkl","wb")
# pickle.dump(data,f)
# f.close()

#3.loads()
# byte_data = pickle.dumps(data)

# original = pickle.loads(byte_data)
# print(original,type(original))


#4.load()
fh = open("data.pkl","wb")
pickle.dump(data,fh)
fh.close()

fh = open("data.pkl","rb")
original = pickle.load(fh)
print(original,type(original))
fh.close()