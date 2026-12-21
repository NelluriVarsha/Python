text = input("Enter string: ")
words = text.split()

lw = words[0]
sw = words[0]

for i in words:
    if len(i) > len(lw):
        lw = i

    if len(i) < len(sw):
        sw = i

print("Longest word:", lw)
print("Shortest word:", sw)
