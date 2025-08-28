'''
You're given a list of numbers. Your task is to find how many pairs of numbers in that list add up to an even number. 
A pair consists of two different numbers from the list. For example, in the list [1, 2, 3, 4], the pairs that sum to an even number are (1, 3) and (2, 4).

Input Format
The first line of each test case contain N, length of array arr.
The second line consist of the array arr

Output Format
For each test case, output on a new line the number of divisible pairs.

'''

# testcase=int(input("enter number of testcases \n"))

arr=[]
N=int(input("enter number of elements in testcase \n"))
for i in range(N):
        element=int(input("enter the elements \n"))
        arr.append(element)

count=0
length=len(arr)
for i in range(length):
        for j in range(i+1, length):
                if(arr[i]+arr[j])%2==0:
                        count+=1

print(count)