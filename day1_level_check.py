"""Day 1 - Python level check (21 December 2026)."""


def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count


# Question 1: add only the odd numbers
nums = [3, 7, 2, 9, 4]
total = 0
for n in nums:
    if n % 2 == 1:
        total += n
print(total)  # 19

# Question 2: count vowels
print(count_vowels("Ganesh"))  # 2

# Question 3: list vs dictionary
scores = [2, 4, 6, 8, 10]
person = {"name": "Ganesh", "goal": "AI engineer"}
print(scores[0])
print(person["goal"])
