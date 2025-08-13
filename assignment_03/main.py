# ✅ Problem 1: Reverse a String
def revers_string(s):
    return s[::-1]
print(revers_string("hello"))



# ✅ Problem 2: Count Vowels in a String
def count_vowels(s):
    vowels = str("aeiouAEIOU")
    count = 0
    for char in s:
        if char in vowels:
            count += 1 
    return count

print(count_vowels("Apple"))




# ✅ Problem 3: Sum of Digits
def sum_of_degit(n):
    total = 0
    for digit in str(n):
        total += int(digit)
    return total

print(sum_of_degit(1234))