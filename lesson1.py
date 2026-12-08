word='python'

print(len(word))
print(word[0])
print(word[-1])
print(word[0:3])
print(word[::-1])

# ==============================

text="  Hello World!  "

print(text.lower())
print(text.strip())
print(text.replace("World", "AI"))
print("Hello" in text)

print("a,b,c".split(","))
print("-".join(["a", "b", "c"]))
print("7".isdigit(), "a".isalpha(), "a1".isalnum())

# ===============================

name = "Simran"
marks=90.56

print(f"{name} scored {marks:.1f}")


# ===============================

for ch in "cat":
    print(ch)

for i in range(5):
    print(i)

for i,ch in enumerate("Cat"):
    print(i,ch)

# ===============================
n=3
while n>0:
    print("hi!")
    n=n-1

    # ===============================

result=""
word="hello"

for ch in word:
    result=ch+result
print(result)


word="banana"
count=0
for ch in word:
    if ch=="a":
        count+=1
print(count)

digits=""
text="a1b2c3"
for ch in text:
    if ch.isdigit():
        digits+=ch
print(digits)


word="hello world"
new_word=""
for ch in word:

    if ch==" ":
        break
    new_word+=ch
print(new_word)

word="hello world"
new_word=""
for ch in word:

    if ch==" ":
        continue
    new_word+=ch
print(new_word)

s="Data Science"
vow="aeiou"
total=0
for ch in s.lower():
    if ch in vow:
        total+=1
print(total,s[5:],s.split())


# Print with positions. 
# show_letters(word: str) -> None prints each letter with its index, such as 0: p, 1: y and so on.
# Use enumerate.

def show_letters(word: str) -> None:
    for i,ch in enumerate(word):
        print(f"{i}:{ch}")

show_letters("python")

#   ==============================

# count_vowels(text: str) -> int returns the number of vowels, counting upper case too. 
# count_vowels("Machine Learning") should give 6. (Pattern 2)

def count_vowels(text: str) -> int:
    vow="aeiouAEIOU"
    total=0
    for ch in text:
        if ch in vow:
            total+=1
    return total

print(count_vowels("Machine Learning"))


# reverse(s: str) -> str reverses a string using a loop, without [::-1].

def reverse_string(s: str) -> str:
    result=""
    for ch in s:
        result=ch+result
    return result

print(reverse_string("Hello Simran!"))


# is_palindrome(s: str) -> bool ignores case and spaces. 
# is_palindrome("Never odd or even") should give True, 
# and is_palindrome("Python") should give False. 
# Hint: clean the string first, then compare it with its reverse.

def is_palindrome(s: str) -> bool:
    s=s.lower().replace(" ","")
    return s==s[::-1]

print(is_palindrome("Never odd or even"))

# clean_words(text: str) -> list[str] lowercases the text, 
# removes punctuation (keeping letters, digits and spaces) and returns the list of words. 
# clean_words("The cat, THE dog. The end!") should give ['the', 'cat', 'the', 'dog', 'the', 'end'].
# (Pattern 3, then .split())

def clean_words(text: str) -> list[str]:
    new_text=""
    for ch in text:
        if ch.isalnum() or ch==" ":
            new_text+=ch
    return new_text.split(" ")

print(clean_words("The cat, THE dog. The end!"))

# compress("aaabbc") returns "a3b2c1".

def compress(s: str) -> str:
    if s=="":
        return s
    result=""
    current=s[0]
    count=1
    for ch in s[1:]:
        if ch==current:
            count+=1
        else:
            result+=current+str(count)
            current=ch
            count=1
    result+=current+str(count)
    return result

print(compress("aaabbaa"))



