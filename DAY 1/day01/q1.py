#Q1:
#Write a Python program that takes a sentence from the user and prints:
#Number of characters
#Number of words
#Number of vowels
  # Hint: Use split(), loops, and vowel checking.

text = input("Enter a sentence: ")

chars = len(text)

words = text.split()
word_count = len(words)

vowel_count = 0
for ch in text:
    if ch in "aeiouAEIOU":
        vowel_count = vowel_count + 1

print("Characters:", chars)
print("Words:", word_count)
print("Vowels:", vowel_count)
