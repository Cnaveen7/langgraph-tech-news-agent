import feedparser


def fetch_tech_news(limit: int = 5):

    url = "https://news.google.com/rss/search?q=technology"

    feed = feedparser.parse(url)

    articles = []

    for entry in feed.entries[:limit]:
        articles.append(
            {
                "title": entry.title,
                "link": entry.link,
                "source": "Google News"
            }
        )

    return articles