text = input()
count = 0

for char in text.lower():
    if char.isalpha() and char not in "aeiou":
        count += 1

print("Consonants =", count)