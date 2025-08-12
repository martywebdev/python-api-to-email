import requests
from dotenv import load_dotenv
import os
load_dotenv()

api_key = os.getenv("API_KEY")
url = f"https://newsapi.org/v2/everything?q=tesla&from=2025-07-12&sortBy=publishedAt&apiKey={api_key}"

response = requests.get(url)
content = response.json()

for article in content['articles']:
    print(article['title'])
    print(article['description'])