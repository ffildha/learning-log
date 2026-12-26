# ---------------------------------------------------------
# Example 1: Retrieve data from a public API
# ---------------------------------------------------------
import requests
url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)
print(response.status_code)
data = response.json()
print(data)
print("User ID:", data["userId"])
print("Post ID:", data["id"])
print("Title:", data["title"])
print("Body:", data["body"])

# ---------------------------------------------------------
# Question 2: Retrieve Nested JSON Data
# ---------------------------------------------------------
# ---------------------------------------------------------
# Question 2: Retrieve Nested JSON Data
# ---------------------------------------------------------

import requests
url = "https://jsonplaceholder.typicode.com/users/2"
response = requests.get(url, timeout=10)
print("Status Code:", response.status_code)
data = response.json()
print("Name:", data["name"])
print("Email:", data["email"])
print("City:", data["address"]["city"])
print("Street:", data["address"]["street"])
print("Zipcode:", data["address"]["zipcode"])
print("Company:", data["company"]["name"])
print("Catchphrase:", data["company"]["catchPhrase"])


# ---------------------------------------------------------
# Question 3: Retrieve Multiple Users Using a Loop
# ---------------------------------------------------------
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url, timeout=10)
print("Status Code:", response.status_code)
data = response.json()
print("Total Users:", len(data))
for user in data:
    print("User ID:", user["id"])
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
    print("-" * 30)


# ---------------------------------------------------------
# Question 4: Safe User Information Retriever
# ---------------------------------------------------------

import requests
try:
    user_id = int(input("Enter user ID: "))
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    print("Name:", data["name"])
    print("Email:", data["email"])
    print("City:", data["address"]["city"])
except requests.exceptions.RequestException as e:
    print("API Error:", e)
except ValueError:
    print("Invalid input. Enter a valid integer.")