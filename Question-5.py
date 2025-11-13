text = input("Enter a string: ")

lower_text = ""
for ch in text:
    if 'A' <= ch <= 'Z':
        lower_text = lower_text + chr(ord(ch) + 32)
    else:
        lower_text = lower_text + ch

freq = {}
for ch in lower_text:
    if 'a' <= ch <= 'z':
        if ch not in freq:
            freq[ch] = 1
        else:
            freq[ch] = freq[ch] + 1

for ch in freq:
    print(ch, "→", freq[ch])
