'''
Series Formula
Given:
Integers a, b, and n
The series is constructed as:

a+2⁰⋅b
a+2⁰⋅b+2¹⋅b
a+2⁰⋅b+2¹⋅b+2²⋅b
a+2⁰⋅b+2¹⋅b+2²⋅b+2³⋅b
...and so on
'''

import math

# Read number of queries
q = int(input())

for _ in range(q):
    a, b, n = map(int, input().split())
    total = a
    for j in range(n):
        total += int(math.pow(2, j)) * b
        print(total, end=' ')
    print()
