import urllib.request
from collections import Counter
import re

def download_text(url):
    # Open the URL and read the content
    response = urllib.request.urlopen(url)
    text = response.read().decode('utf-8')
    return text

def count_words(text):
    # Remove punctuation and split the text into words
    words = re.findall(r'\b\w+\b', text.lower())
    # Count the occurrences of each word
    word_count = Counter(words)
    return word_count

def main():
    url = 'https://www.gutenberg.org/cache/epub/4300/pg4300.txt'  # Replace with your URL
    text = download_text(url)
    word_count = count_words(text)
    for word, count in word_count.items():
        print(f'{word}: {count}')
    #print(word_count)
if __name__ == "__main__":
    main()
    
'''
=======================================================
=======================================================
=======================================================
=======================================================
'''

import urllib.request
from collections import Counter
import re
from multiprocessing import Pool
import logging
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except ValueError:
        return False

def download_and_count(url):
    if not is_valid_url(url):
        logger.error(f"Invalid URL: {url}")
        return Counter()
    try:
        response = urllib.request.urlopen(url, timeout=10)
        text = response.read().decode('utf-8')
        words = re.findall(r"\b[\w\'-]+\b", text.lower())
        return Counter(words)
    except urllib.error.HTTPError as e:
        logger.error(f"HTTP error processing {url}: {e}")
    except urllib.error.URLError as e:
        logger.error(f"URL error processing {url}: {e}")
    except Exception as e:
        logger.error(f"General error processing {url}: {e}")
    return Counter()

def merge_counters(counters):
    total_count = Counter()
    for counter in counters:
        total_count.update(counter)
    return total_count

def main(urls):
    with Pool(processes=8) as pool:
        counters = pool.map(download_and_count, urls)
    total_word_count = merge_counters(counters)
    for word, count in total_word_count.items():
        print(f'{word}: {count}')

if __name__ == "__main__":
    urls = ["http://example.com/some-text-file1.txt", "http://example.com/some-text-file2.txt"]
    main(urls)
    
'''
=======================================================
=======================================================
=======================================================
=======================================================
'''

import urllib.request
from collections import Counter
import re
from multiprocessing import Pool

def download_and_count(url):
    try:
        response = urllib.request.urlopen(url)
        text = response.read().decode('utf-8')
        words = re.findall(r'\b\w+\b', text.lower())
        return Counter(words)
    except Exception as e:
        print(f"Error processing {url}: {e}")
        return Counter()

def merge_counters(counters):
    total_count = Counter()
    for counter in counters:
        total_count.update(counter)
    return total_count

def main(urls):
    with Pool(processes=8) as pool:  # Adjust the number of processes as needed
        counters = pool.map(download_and_count, urls)
    total_word_count = merge_counters(counters)
    for word, count in total_word_count.items():
        print(f'{word}: {count}')

if __name__ == "__main__":
    urls = ["http://example.com/some-text-file1.txt", "http://example.com/some-text-file2.txt"]  # Replace with your list of URLs
    main(urls)