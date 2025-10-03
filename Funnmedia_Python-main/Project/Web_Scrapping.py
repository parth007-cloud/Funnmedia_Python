import threading
import requests
from bs4 import BeautifulSoup

def fetch_content(url):
    """
    Fetches and parses the content of a URL, then prints its character count.
    """
    try:
        response = requests.get(url)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()  
        soup = BeautifulSoup(response.content, 'html.parser')
        print(f"Fetched {len(soup.text)} characters from {url}")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")

# --- User Input Section ---
urls = []
try:
    num_urls = int(input("How many URLs do you want to scrape? "))
    for i in range(num_urls):
        url = input(f"Enter URL #{i + 1}: ")
        urls.append(url)
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

# --- Multithreading Section ---
threads = []

# Create and start a thread for each URL
for url in urls:
    thread = threading.Thread(target=fetch_content, args=(url,))
    threads.append(thread)
    thread.start()
    print(f"Started thread for {url}")

# Wait for all threads to complete their execution
for thread in threads:
    thread.join()
    
print("\nAll threads have completed.")
print("All web pages fetched.")