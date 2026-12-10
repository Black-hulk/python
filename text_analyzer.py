#Python Text Analyzer

text=str(input("Enter Your Text: "))


clean_text=text.strip()


#Total Character
total_char=len(clean_text)

#Total Character Without Space

total_char_without_space=len(clean_text.replace(" ", ""))

#Total Words
words=clean_text.split()
total_words=len(words)

#Total Sentense
total_sentense= clean_text.count(".")+clean_text.count("!")+clean_text("?")

#count of vowerls and Consonants
vowels="aeiou"
vowel_count=0
consonants_count=0

for char in clean_text.lower():
    if char in vowels:
        vowel_count += 1
    else:
        consonants_count+=1

#upper case text and lower case text

upper_case=clean_text.upper()
lower_case=clean_text.lower()

#find most common word
word_count={}
for word in words:
    word=word.lower().strip(".,!?;:")

    if word:
        word_count[word]=word_count.get(word,0)+1

if word_count:
    most_common_word=max(word_count,key=word_count.get)
else:
    most_common_word="none"


print(total_char)
print(total_char_without_space)
print(total_words)
print(vowel_count)
print(consonants_count)
print(upper_case)
print(lower_case)
print(most_common_word)

