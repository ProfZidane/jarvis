from googlesearch import search
import requests
from bs4 import BeautifulSoup
import re


def google_search(query, num_results=5):
    search_results = []
    for result in search(query, num_results=num_results, lang="en"):
        search_results.append(result)
    return search_results

def scrape_webpage(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    return soup.get_text()



def clean_scraped_text(url):
    # Step 1: Scrape the web content
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Step 2: Remove script and style elements (JavaScript and CSS)
    for script in soup(["script", "style"]):
        script.extract()  # Remove script and style elements

    # Step 3: Get the plain text
    text = soup.get_text()

    # Step 4: Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text)  # Replace multiple spaces/newlines with single space
    
    # Step 5: Optionally, clean further (e.g., remove special characters)
    text = re.sub(r'[^\w\s.,!?-]', '', text)  # Remove all special characters except basic punctuation
    
    # Step 6: Normalize text (lowercase)
    text = text.lower()

    return text.strip()

# Utility function to truncate text to fit within the token limit
def truncate_to_max_tokens(text, max_tokens):
    tokens = text.split()  # Tokenize based on spaces (simplified tokenization)
    return " ".join(tokens[:max_tokens])


""" # Call the function to search for the query
search_query = "What is the capital of France?"
search_results = google_search(search_query)
print(search_results)


# Example usage
for url in search_results:
    #webpage_text = scrape_webpage(url)
    cleaned_text = clean_scraped_text(url)
    print(cleaned_text) 
    truncated_text = truncate_to_max_tokens(cleaned_text, 100)
    print(truncated_text)  """
    