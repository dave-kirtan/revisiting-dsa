n=int(input("enter the size of arr "))
arr=[]
for _ in range(n):
 elements=int(input("enter each element \n"))
 arr.append(elements)

length=len(arr)
sum_sub_arr=[]

sub_arr=[]

initial=0

#for i in range(length):

while(initial!=length-1):
 x=length
 sum_s=0 
 sum_all=[]
 sub_arr=arr[initial:x]
 while(x!=0):
  sum_s+=sum(sub_arr)
  sum_all.append(sum_s)
  x=x-1
 initial+=1
 sum_all.sort()
 #print("Sum all ",sum_all)
 length_sum_all=len(sum_all)-1
 sum_sub_arr.append(sum_all[0])
 #print("Sum_sub_arr ",sum_sub_arr)

sum_sub_arr.sort()
print(sum_sub_arr[-1])

 
'''
[2,3,-8,7,-1,2,3]  
2+3-8+7-1+2+3=8
2+3-8+7-1+2=5
2+3-8+7-1=3
2+3-8+7=4
2+3-8=-3
2+3=5
2=2
sum=[8,5,3,4,-3,5,2], keep only 8 (max)
3-8+7-1+2+3=6
3-8+7-1+2=3
3-8+7-1=1
3-8+7=2
3-8=-5
3=3
sum=[6,3,1,2,-5,3], keep only 6 (max)
-8+7-1+2+3=3
-8+7-1+2=0
-8+7-1=-2
-8+7=-1
-8=-8
sum=[3, 0,-2,-1,-8], keep only 3 (max)
7-1+2+3=11
7-1+2=8
7-1=6
7=7
sum=[11,8,6,7], keep only 11 (max)
-1+2+3=4
-1+2=1
-1=-1
sum=[4,1,1], keep only 4 (max)
2+3=5
2=2
sum=[5,2], keep only 5 (max)
3=3
sum=[3], keep 3

finally we have: [8,6,3,11,4,5,3]
sort()= [3,3,4,5,6,8,11]
print(arr.length) #11

'''
