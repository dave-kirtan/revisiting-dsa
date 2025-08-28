def binary_search(list, item):
  
  list1=str(list)
  item1=str(item)
  low = 0  
  high = len(list1)-1        
  while low <= high:
    mid = (low + high)
    guess = list1[mid]
    if (guess == item1):     
      return mid
    if (guess > item1):
      high = mid - 1
    else:
      low = mid + 1

  return None


elements = int(input("enter total number of elements"))
for i in range(elements):
  my_list = int(input("enter each element"))
number=int(input("enter a number whose position is to be found"))

print(binary_search(my_list, number)) 
 
