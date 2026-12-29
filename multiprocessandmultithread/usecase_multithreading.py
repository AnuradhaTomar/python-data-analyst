# Multi threading I/O bound tasks-
#scenario-Web Scrapping

import threading
import requests
from bs4 import BeautifulSoup

urls = [
    "https://www.example.com",
    "https://www.example.org",
    "https://www.example.net"
]

def fetch_urls(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content,'html.parser')
    print(f'fetched {len(soup.text)} characters from {url}')
threads = []
for url in urls:
    thread = threading.Thread(target=fetch_urls,args=(url,))
    threads.append(thread)
    thread.start()
    
for thread in threads:
    thread.join()
    
