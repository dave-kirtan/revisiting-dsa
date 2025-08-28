import math
input=int(input("enter a number"))
input_d=input
input_f=input
sum=0
count=0
while(input_d>0):
 r1=input_d%10
 if(input_d!=0):
  count=count+1
 input_d=input_d//10

while(input>0):
 r=input%10
 sum=sum+r**count
 #sum=sum+math.pow(r,count)
 input=input//10
	
if(input_f==sum):
 print("It is an Armstrong number")
else:
 print("It is not an Armstrong number")

