# Import instaloader
import instagram

# Create an instance of Instaloader
L = instagram.Instaloader()

# Specify the Instagram username of the public account
username = 'public_username'  # Replace with the actual public username

# Download all posts from the public profile
L.download_profile(username, profile_pic=True, posts=True)

print(f"Downloaded posts from the public profile: {username}")

