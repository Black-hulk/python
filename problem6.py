#List Comprehension prbobems
#Problem 6: Extract Words with More Than 4 Letters


texts=["the","so","apple","nothing","not","hush","number","name"]

result=[text for text in texts if len(text)>4]

print(result)