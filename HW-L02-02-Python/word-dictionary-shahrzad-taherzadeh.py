
userInput = input("Please write your sentence: ")
lowerInput = userInput.lower()

punctuationMarks = ".,!?;:'\"()"

for mark in punctuationMarks:
    lowerInput = lowerInput.replace(mark, " ")

words = lowerInput.split()

wordCounts = {}

for word in words:
    if word in wordCounts:
        wordCounts[word] += 1
    else:
        wordCounts[word] = 1

print(wordCounts)
