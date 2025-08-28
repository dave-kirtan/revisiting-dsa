import sys
n=int(input("enter n "))
d=int(input("enter d "))

arr=[]

for _ in range(n): 
 elements=int(input("enter elements \n"))
 arr.append(elements)

length=len(arr)
if(d<=n):
 new_arr=arr[d:length]
 for i in range(0, d):
  new_arr.append(arr[i])
 print(new_arr)
else:
 new_d=d-n
 new_arr=arr[new_d:length]
 for i in range(0, new_d):
  new_arr.append(arr[i])
 print(new_arr)
  
