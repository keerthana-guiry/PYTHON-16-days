#Count the vowels in a sentence.
s=input("Enter sentence:")
v=0
for i in s:
    if i=='a'or i=='A'or i=='e'or i=='E'or i=='i'or i=='I'or i=='o'or i=='O'or i=='u'or i=='U':
        v+=1
print("vowel count:",v)

#Check whether a word is a palindrome, ignoring case.
word = input("Enter word: ").lower()

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")