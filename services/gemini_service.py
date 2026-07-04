import os

from google import genai
from config.settings import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def summarize_articles(articles):

    prompt = """
You are a technology news analyst.

Summarize the following news articles into concise bullet points.

Articles:

"""

    for i, article in enumerate(articles, 1):
        prompt += f"{i}. {article['title']}\n"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text