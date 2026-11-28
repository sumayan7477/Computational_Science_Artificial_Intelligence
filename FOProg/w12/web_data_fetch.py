import requests


def fetch_posts():
    # API endpoint for fetching posts
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        # Send a GET request to the API
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors

        # Parse the JSON response
        posts = response.json()

        # Display the titles of the posts
        print("Post Titles:")
        for post in posts:
            print(f"- {post['title']}")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")


# Run the function
fetch_posts()
