'''
You are given a number N, and your task is to determine whether it is a "Good Number" or not. 
A Good Number is defined as a number that is divisible by the sum of its own digits. 
If the number is divisible by the sum of its digits, it is classified as Good, otherwise, it is classified as Bad.
'''

N=int(input("enter a number \n"))
sum=0
n=N
for i in range(N):
    r=N%10
    sum=sum+r
    N=N//10


if n%sum==0:
    print("Good Number")
else:
    print("Bad Number")