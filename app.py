import requests

response = requests.get("https://official-joke-api.appspot.com/random_joke")
joke = response.json()

print("Here's a joke for you:")
print(f"Setup: {joke['setup']}")
print(f"Punchline: {joke['punchline']}")
import requests

response = requests.get("https://official-joke-api.appspot.com/random_joke")
joke = response.json()

print("Here's a joke for you:")
print(f"Setup: {joke['setup']}")
print(f"Punchline: {joke['punchline']}")
