name = input("Enter your full name: ")
space_pos = -1
for i in range(len(name)):
    if name[i] == " ":
        space_pos = i
        break
if space_pos != -1:
    first = name[0]
    last = name[space_pos + 1]
else:
    first = name[0]
    last = ""
if 'a' <= first <= 'z':
    first = chr(ord(first) - 32)
if last != "" and 'a' <= last <= 'z':
    last = chr(ord(last) - 32)
print("Your initials are:", first + "." + last)
