#Return how many vowels (a, e, i, o, u) are in the text.
def vowels(text):
    count=0
    nowtext = text.lower()
    for i in nowtext:
        if i in "aeiou":
            counst+=1
    return count
text = input("enter the text:")
print("no of vowels present in the given string is :",vowels(text))    