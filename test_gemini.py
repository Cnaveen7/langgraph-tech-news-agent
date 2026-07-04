from services.news_service import fetch_tech_news
from services.gemini_service import summarize_articles


articles = fetch_tech_news()

summary = summarize_articles(articles)

print(summary)