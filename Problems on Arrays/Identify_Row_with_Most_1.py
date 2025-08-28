n=int(input("enter number of rows n \n"))
print("enter space-separated 0 or 1 for each row")

mat = [list(map(int,input().split())) for i in range(n)] 
max_count = -1
row_index = -1

for i in range(n):
    ones = sum(mat[i])   # count number of 1’s in row i
    if ones > max_count:
        max_count = ones
        row_index = i

print("Row with most 1's:", row_index, "with", max_count, "ones")
