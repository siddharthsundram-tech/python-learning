arr = [1,2,3,4,5]

arr.append(10)

arr.extend([10,20,30,40])
arr.insert(5,23)
arr.remove(40)
arr.pop(2)

arr.pop()
del arr[5]
a = arr[1:5:2]
b = arr.count(10)
print(arr)
print(a)
print(b)

for i in range(len(arr)):
    print(arr[i])

for a in arr:
    print(a)

for i,v in enumerate(arr):
    print(i,v)