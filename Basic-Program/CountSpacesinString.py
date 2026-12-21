text = input("Enter string: ")
c = 0

for i in text:
    if i == " ":
        c += 1

print("Spaces:", c)
