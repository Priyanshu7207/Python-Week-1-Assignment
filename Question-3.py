word = input("Enter a word: ")
index = int(input("Enter starting index: "))

sub = ""
for i in range(index, len(word)):
    sub = sub + word[i]

print('Substring from index', index, ': "' + sub + '"')
