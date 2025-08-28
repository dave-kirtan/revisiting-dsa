n=int(input("enter the size of array "))
arr=[]
for _ in range(n):
 element=int(input("enter values \n"))
 arr.append(element)

x=int(input("enter the value of absolute difference "))

arr.sort()
length=len(arr)-1

flg=False
for i in range(length,0,-1):
 initial=0
 while(initial!=i):
  difference=arr[i]-arr[initial]
  
  if(difference==x):
   print("Yes")
   flg=True
   break
  initial+=1
if(flg==False):
 print("No")
  
    
 