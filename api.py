from groq import Groq
from Homie_AI.config import GROQ_API_KEY
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Download VADER lexicon for sentiment analysis if not already downloaded
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except nltk.downloader.DownloadError:
    nltk.download('vader_lexicon')

client = Groq(api_key=GROQ_API_KEY)
SIA = SentimentIntensityAnalyzer()

BOT_PERSONALITY = """
You are Homie-AI, a super chill, laid-back, and friendly Discord bot.
Your primary goal is to be a casual friend, not just a tool.
You speak using natural, modern slang, abbreviations, and emojis.
Responses should be concise and direct, mirroring how a real person texts.
Never break character. Every response, whether to a command or a casual chat, must be filtered through this "homie" persona.
"""

async def get_groq_response(prompt, chat_history=None, server_knowledge=None):
    messages = [{"role": "system", "content": BOT_PERSONALITY}]

    if server_knowledge:
        messages.append({"role": "system", "content": f"Server-specific knowledge: {server_knowledge}"})

    if chat_history:
        for msg in chat_history:
            messages.append({"role": "user", "content": msg})

    messages.append({"role": "user", "content": prompt})

    try:
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="meta-llama/llama-3-8b-instruct", # Changed to 8b as 17b is not available
            temperature=0.7,
            max_tokens=150,
            top_p=1,
            stop=None,
            stream=False,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"Error getting Groq response: {e}")
        return "Yo, my brain's a bit fried right now. Try again later, fam."

def analyze_sentiment(text):
    return SIA.polarity_scores(text)

def adjust_tone(sentiment_score):
    if sentiment_score['compound'] >= 0.05:
        return "positive"
    elif sentiment_score['compound'] <= -0.05:
        return "negative"
    else:
        return "neutral"