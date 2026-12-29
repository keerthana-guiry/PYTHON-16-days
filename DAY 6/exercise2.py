#Find the largest number in a list without using max().
l=[23,32,8,90]
large=0
for i in l:
    if i > large:
        large=i
print("Largest value:",large)

#Count how often each word appears in a sentence, using a dictionary.
sentence = input("Enter a sentence: ").lower()
counts = {}

for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(word, count)