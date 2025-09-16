import requests
import os
from urllib.parse import urlparse

def download_image():
    try:
        url = input("Enter image URL: ")
        os.makedirs("Fetched_Images", exist_ok=True)
        
        filename = os.path.basename(urlparse(url).path) or "downloaded_image.jpg"
        save_path = os.path.join("Fetched_Images", filename)
        
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(8192):
                file.write(chunk)
                
        print(f"Image saved to {save_path}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")
    except IOError as e:
        print(f"Error saving image: {e}")

if __name__ == "__main__":
    download_image()