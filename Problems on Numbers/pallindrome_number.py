input=int(input("enter a number \n"))
rev_n=0
input_d=input
while(input>0):
 last_dig=input%10
 rev_n=(rev_n*10)+last_dig
 input=input//10

if(input_d==rev_n): 
 print("It is a pallindrome number") 
else:
 print("It is not a pallindrome number") 
 
