from newsapi import NewsApiClient
from config import NEWS_API_KEY

newsapi = NewsApiClient(api_key=NEWS_API_KEY)

def get_top_news(category="technology"):
    data = newsapi.get_top_headlines(
        language="en",
        category=category,
        page_size=5
    )

    return data["articles"]