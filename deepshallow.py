import copy 
data = [[1,2],[3,4]]

shallow = copy.copy(data)
deep = copy.deepcopy(data)

data[0][0] = 100

print('original', data)
print("shallow", shallow)
print("deep",deep)