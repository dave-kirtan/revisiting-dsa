'''
Vehicle Manufacturing
You are tasked with determining the number of two-wheelers and four-wheelers that need to be manufactured based on the given total number of vehicles and the total number of wheels.
You are provided with two integers:
v: the total number of vehicles (both two-wheelers and four-wheelers).
w: the total number of wheels for all the vehicles combined.
Your task is to calculate and print how many two-wheelers and four-wheelers must be manufactured based on the input data. If it's not possible to manufacture such a combination, print −1

Input:
12 (vehicles)
34 (wheels)
10 (vehicles)
25 (wheels)

Output:
7 5
-1

Explanation:
Test Case 1: You have 12 vehicles in total and 34 wheels, which is possible with 7 two-wheelers and 5 four-wheelers.
Test Case 2: it is not possible to have 25 wheels with 10 vehicles, so the output is -1.
'''

v=int(input("enter number of vehicles "))
w=int(input("enter number of wheels "))

if w % 2 != 0 or w < v*2 or w > v*4:
    print(-1)
else:
    find_cars=(w//2)-v
    balance_wheels=w-(find_cars*4)
    find_bikes=balance_wheels//2

    if((find_bikes<0) or (find_cars<0)):
        print(-1)
    elif find_bikes+find_cars==v:
        print(f"Total {find_cars} four-wheelers and {find_bikes} two-wheelers can be manufactured")
    else:
        print(-1)