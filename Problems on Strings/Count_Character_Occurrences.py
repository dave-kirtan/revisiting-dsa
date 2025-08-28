'''
You are given two strings, str1 and str2. Your mission is to calculate the total number of occurrences of each unique character
of str2 within the string str1. 
The task is to find the sum of occurrences of all unique characters from str2 in str1 and return this total count.
'''

str1=str(input("enter str 1 \n"))
str2=str(input("enter str 2 \n"))
count=0

for ch in set(str2):  # take unique characters only
    count += str1.count(ch)

print(count)