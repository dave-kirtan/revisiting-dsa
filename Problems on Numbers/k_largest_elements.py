n=int(input("enter the size of arr "))
k=int(input("enter the value of k "))
arr=[]

for _ in range(n):
 elements=int(input("enter each element \n"))
 arr.append(elements)

arr.sort()
new_arr=[]
length=len(arr)-1
for i in range(length, -k, -1):
 new_arr.append(arr[i])

print(new_arr[:k]) 
