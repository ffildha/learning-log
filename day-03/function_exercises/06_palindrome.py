# Check whether the given text is a palindrome (reads the same forwards and backwards), ignoring case and spaces.

def palli(text):
    ntext=text.lower()
    ntext=ntext.replace(" ","")
    return ntext == ntext[::-1]
text = input("enter the text:")
print(palli(text))