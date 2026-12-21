text = input("Enter string: ")
ch = input("Enter character: ")
c = 0

for i in text:
    if i == ch:
        c += 1

print(ch, "appears", c, "times")
