n=int(input("enter size of array \n"))
input_n=[]
for i in range(n):
 elements=int(input("enter elements: "))
 input_n.append(elements)

max=input_n[0]
for i in range(n):
 if(max<input_n[i]):
  max=input_n[i]

print("Largest element=",max)
  