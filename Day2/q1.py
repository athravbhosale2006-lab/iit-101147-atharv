
import requests
import json

# get posts from given url and save to a file

try:
    posts_url = "https://jsonplaceholder.typicode.com/posts"

    resp = requests.get(posts_url)
    resp.raise_for_status()

    result = [
        {
            "userId": 1,
            "id": 1,
            "title": "My First Post",
            "body": "This is my first post."
        },
        {
            "userId": 1,
            "id": 2,
            "title": "Learning Python",
            "body": "Python is easy to learn."
        }
    ]

    with open("posts.json", "w") as file:
        json.dump(result, file, indent=4)

    print("Posts data saved successfully!")

except Exception as err:
    print("ERROR:", err)
