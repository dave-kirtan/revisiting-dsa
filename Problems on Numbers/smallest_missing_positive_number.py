n=int(input("enter the size of array \n"))
arr=[]
for i in range(n):
 element=int(input("enter the values \n"))
 arr.append(element)

arr.sort()

missing_number=1

for i in arr:
 if i==missing_number:
  missing_number+=1
 elif i>missing_number:
  break

print(missing_number)
   
  
  

 
