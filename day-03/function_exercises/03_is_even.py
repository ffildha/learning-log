#Return True if the number is even, otherwise False.

def evenorodd(num):
    if num%2==0:
        return True
    else:
        return False

num=int(input("enter a number:"))
result = evenorodd(num)
print(num,"is even number:",result)