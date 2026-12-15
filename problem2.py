#List Comprehension prbobems
#Problem 2: Find Even Numbers

numbers=[5,8,9,8,9,865,5,2,9,896,98,25,3,11]

even_numbers= [num for num in numbers if num%2==0 ]
print(even_numbers)