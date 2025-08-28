import random
import sys
from itertools import combinations

n=int(input("enter size of array arr "))
m=int(input("enter the number of students "))

arr=[]

for _ in range(n):
 elements=int(input("enter number of chocolates \n"))
 arr.append(elements)

new_arr=[]
length=len(arr)

if(m>length or m==0):
 print("Error: Number of students cannot be 0 or more than number of chocolates")
 sys.exit()

all_combinations=list(combinations(arr, m))
num_combinations=len(all_combinations)

min_diff=[]

for i in range(length): 
 while(num_combinations!=0):
  new_arr=random.sample(arr, m)
  new_arr.sort()
  new_length=len(new_arr)-1
  result=new_arr[new_length]-new_arr[0]
  min_diff.append(result)
  num_combinations-=1

min_diff.sort()
print(min_diff[0])



 