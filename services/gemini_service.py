import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
)


def summarize_articles(articles):

    prompt = """
You are a technology news analyst.

Summarize the following news articles into concise bullet points.

Articles:

"""

    for i, article in enumerate(articles, 1):
        prompt += f"{i}. {article['title']}\n"

    response = llm.invoke(prompt)

    return response.content