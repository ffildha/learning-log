#Return the average of a list of numbers. If the list is empty, return 0.

def avg(num):
    if len(num)==0:
        return 0
    else:
        return sum(num)/len(num)

num=[]
n=int(input("enter the number of elements:"))
for i in range(n):
    ele=int(input("enter the element:"))
    num.append(ele)
print("List:",num)
print("average of the given lis is:",avg(num))
