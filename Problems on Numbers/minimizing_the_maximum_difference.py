n=int(input("enter total number of towers ")) 
k=int(input("enter k "))
arr=[]

for _ in range(n):
 towers=int(input("enter height of each tower \n"))  
 arr.append(towers)

length=len(arr)
new_arr=[]

for i in range(length):
 if(arr[i]>k):
  result=arr[i]-k
 elif(arr[i]==k):
  continue
 else:
  result=arr[i]+k
 new_arr.append(result)

new_arr.sort()
new_length=len(new_arr)-1
difference=new_arr[new_length]-new_arr[0]
print(difference)  