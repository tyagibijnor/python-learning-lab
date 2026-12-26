import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"

# 1. GET - Fetch all posts
response = requests.get(BASE_URL, timeout=10)
print("\nGET - All Posts:", response.status_code)
print(response.json()[:2])

# 2. GET - Fetch one post
try:
    response = requests.get(f"{BASE_URL}/1", timeout=10)

    print("\nGET - Single Post:", response.status_code)
    print(response.json())

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")

except requests.exceptions.RequestException as error:
    print("API request failed:", error)

# 3. POST - Create a new post
new_post = {
    "title": "Learning REST API",
    "body": "Practising POST using Python requests.",
    "userId": 1
}

response = requests.post(BASE_URL, json=new_post)
print("\nPOST - Create Post:", response.status_code)
print(response.json())

# 4. PUT - Replace the complete post
updated_post = {
    "id": 1,
    "title": "Updated REST API",
    "body": "Practising PUT request.",
    "userId": 1
}

response = requests.put(f"{BASE_URL}/1", json=updated_post)
print("\nPUT - Update Post:", response.status_code)
print(response.json())

# 5. PATCH - Update only the title
response = requests.patch(
    f"{BASE_URL}/1",
    json={"title": "Partially Updated Title"}
)
print("\nPATCH - Partial Update:", response.status_code)
print(response.json())

# 6. DELETE - Delete a post
response = requests.delete(f"{BASE_URL}/1")
print("\nDELETE - Delete Post:", response.status_code)
print("Post deleted:", response.status_code == 200)
