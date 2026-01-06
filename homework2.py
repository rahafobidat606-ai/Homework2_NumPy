import numpy as np

arr = np.array([[10,20,30],
                [40,50,60],
                [70,80,90]])

print(arr)

print(arr[2,0])

print(arr[:,1])

print(arr.dtype)

c = arr.copy()
c[0,0] = 999
print(c)
print(arr)

v = arr.view()
v[0,0] = 888
print(v)
print(arr)

print(arr.shape)

for i in range(3):
    for j in range(3):
        print(arr[i,j], i, j)

a = np.ones((3,3), int)

print(np.vstack((arr,a)))
print(np.hstack((arr,a)))

s = np.hsplit(arr,3)
for x in s:
    print(x)

print(np.where(arr == 60))

print(np.sort(arr, axis=1))

print(arr[arr > 50])

r = np.random.randint(1,101,(2,3))
print(r)

print(np.sqrt(arr))
