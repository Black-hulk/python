#List Comprehension prbobems
#Problem 5: Replace Negative Numbers with Zero

numbers=[56,-25,8,9,3,-66,63,8,-25,-5]

replece_neg=[0 if num <0 else num for num in numbers]

print(replece_neg)