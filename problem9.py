#Problem 9: Flatten a Nested List

nested_list=[
    [1,3,9],
    [4,58,6],
    [48,9,87]
]

list=[num for row in nested_list for num in row]

print(list)