import requests


def fetch_posts():
    # API endpoint for fetching posts
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        # Send a GET request to the API
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors

        # Parse the JSON response
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return []


def filter_posts_by_user(posts, user_id):
    """Return posts that match the given userId."""
    filtered_posts = []
    for post in posts:
        if post["userId"] == user_id:
            filtered_posts.append(post)
    return filtered_posts


def main():
    # Fetch all posts
    posts = fetch_posts()

    if not posts:
        print("No posts available.")
        return

    # Prompt the user to enter a userId for filtering
    try:
        user_id = int(input("Enter the userId to filter posts by: "))
        filtered_posts = filter_posts_by_user(posts, user_id)

        # Display filtered posts
        if filtered_posts:
            print(f"Posts by userId {user_id}:")
            for post in filtered_posts:
                print(f"- {post['title']}")
        else:
            print(f"No posts found for userId {user_id}.")
    except ValueError:
        print("Invalid userId. Please enter a number.")


# Run the program
if __name__ == "__main__":
    main()
