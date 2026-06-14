
from news_tool import get_top_news

print("GLOBAL NEWS AGENT")
print("-" * 40)

news = get_top_news("technology")

for i, article in enumerate(news, 1):
    print(f"\n{i}. {article['title']}")
    print(f"Source: {article['source']}")
    print(f"Description: {article['description']}")