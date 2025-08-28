'''
Problem link: https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/description/
'''




a=int(input("enter a number \n"))
sum=0
product=1
a_product=a
a_sum=a
for i in range(a_sum):
 rs=a_sum%10
 sum=sum+rs
 a_sum=a_sum//10 


for i in range(a_product):
 rp=a_product%10
 product=product*rp 
 a_product=a_product//10
 if(a_product==0):
  break

print(product-sum) 