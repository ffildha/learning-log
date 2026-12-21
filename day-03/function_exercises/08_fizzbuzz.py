# Generate a list from 1 to n, replacing multiples of 3 with Fizz,
# multiples of 5 with Buzz, and multiples of both with FizzBuzz.

def fizzbuzz(n):
    result = []

    for i in range(1, n+1):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")

        elif i % 3 == 0:
            result.append("Fizz")

        elif i % 5 == 0:
            result.append("Buzz")

        else:
            result.append(i)

    return result


n = int(input("Enter a number: "))
print(fizzbuzz(n))