words = []

for i in range(1, 6):
    word = input(f"Enter word #{i}: ")
    words.append(word.lower())

words.append("DONE")

print('Original list : ', words)

oohs = []
for word in words:
    if 'o' in word:
        oohs.append(word)
        print(f"Copying the word {word} to the new list ")

print('New list: ', oohs)
