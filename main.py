import requests
from dotenv import load_dotenv
import os
from send_email import send_brevo_email



load_dotenv()

api_key = os.getenv("NEWS_API_KEY")
topic = "tesla"
url = (f"https://newsapi.org/v2/everything?"
       f"q={topic}&"
       f"from=2025-07-12&"
       f"sortBy=publishedAt&"
       f"apiKey={api_key}&"
       f"language=en")

response = requests.get(url)
content = response.json()


body = ""
try:
    for article in content['articles'][:20]:
          body += (
              f"<div style='margin-bottom:20px;'><strong>{article['title']}</strong><br>{article['description']}<br>"
              f"<strong>Source:</strong> <a href='{article['url']}'>{article['url']}</a><br>"
              f"</div>"
          )
    send_brevo_email(body)
except KeyError:
    print("No articles found or error in response format.")