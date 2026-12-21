text = input("Enter string: ")
word = input("Enter word: ")
c = 0

for i in text.split():
    if i == word:
        c += 1

print(c)
