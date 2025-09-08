# image_downloader.py
# This script downloads an image from a given URL and saves it to a local directory.

import os
import requests
from urllib.parse import urlparse

# Note: If the 'requests' library is not installed, you can install it by running:
# pip install requests

def download_image(image_url, save_directory="Fetched_Images"):
    """
    Downloads an image from a URL and saves it to a specified directory.

    Args:
        image_url (str): The URL of the image to download.
        save_directory (str): The name of the directory to save the image in.
    """
    print(f"Attempting to download image from: {image_url}")

    # Practicality & Sharing: Ensure the save directory exists.
    # The 'exist_ok=True' flag prevents an error if the directory already exists.
    try:
        os.makedirs(save_directory, exist_ok=True)
    except OSError as e:
        print(f"Error creating directory {save_directory}: {e}")
        return

    try:
        # Respect: Make a request to the URL and check for a successful response.
        # We use stream=True to handle large files efficiently without
        # loading the entire file into memory at once.
        response = requests.get(image_url, stream=True)
        response.raise_for_status()  # This will raise an HTTPError for bad responses (4xx or 5xx)

        # Community: Extract the filename from the URL to give it a meaningful name.
        # This makes the saved image organized and easy to share.
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            # Fallback for URLs without a filename in the path
            filename = "downloaded_image.jpg"

        file_path = os.path.join(save_directory, filename)

        # Save the image to the created directory in binary mode.
        with open(file_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        print(f"Successfully downloaded and saved the image to: {file_path}")

    except requests.exceptions.RequestException as e:
        # Respect: Handle any requests-related errors gracefully.
        print(f"Error downloading the image: {e}")
    except Exception as e:
        # Catch any other unexpected errors.
        print(f"An unexpected error occurred: {e}")

# --- Main Execution Block ---
if __name__ == "__main__":
    print("--- Image Downloader Tool ---")
    
    # Practicality: Get a URL from the user.
    image_url_input = input("Please enter the URL of the image you want to download: ")

    if image_url_input:
        download_image(image_url_input)
    else:
        print("No URL provided. Exiting.")
