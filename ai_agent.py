from langchain_ollama import OllamaLLM
from news_tool import get_top_news

llm = OllamaLLM(model="gemma3:4b")

news = get_top_news("technology")

news_text = ""

for article in news:
    news_text += f"""
Title: {article['title']}
Description: {article['description']}
"""

response = llm.invoke(
    f"""
You are a professional news analyst.

Read the following news articles and provide:

1. Overall summary
2. Top 3 most important stories
3. Main trends

News:

{news_text}
"""
)

print(response)