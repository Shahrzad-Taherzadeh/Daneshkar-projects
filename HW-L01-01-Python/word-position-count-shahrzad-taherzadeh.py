import string


sentenceInput = input("Please write your sentence => ")
searchWord = input("What word are you looking for? ")
index = sentenceInput.index (searchWord)

print("The index of the first character of the selected word:", index)