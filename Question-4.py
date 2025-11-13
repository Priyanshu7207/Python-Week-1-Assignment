password = input("Enter your password: ")

letters = 0
numbers = 0
specials = 0
special = "@#$%&"

for ch in password:
    if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
        letters += 1
    elif '0' <= ch <= '9':
        numbers += 1
    else:
        for s in special:
            if ch == s:
                specials += 1

if len(password) < 6 or (letters > 0 and numbers == 0 and specials == 0):
    print("Password Strength: Weak")
elif len(password) >= 6 and letters > 0 and numbers > 0 and specials == 0:
    print("Password Strength: Moderate")
elif len(password) >= 8 and letters > 0 and numbers > 0 and specials > 0:
    print("Password Strength: Strong")
else:
    print("Password Strength: Weak")
