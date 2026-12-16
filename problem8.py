#List Comprehension prbobems
#Problem 8: Find Common Elements Between Two Lists

list1=[10,56,9,6,25,6,5,54]
list2=[52,10,9,64,8,54,1]

result=[num for num in list1 if num in list2]

print(result)