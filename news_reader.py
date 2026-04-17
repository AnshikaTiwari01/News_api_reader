import requests
from datetime import datetime, timedelta

# 🔑 Replace with your actual API key
API_KEY = "89478eef37a9450c89ff1841f77e5d4c"

# 📌 Take user input
topic = input("Enter the topic you want to read about: ")
print(f"You have chosen the topic: {topic}")

# 📅 Get last 7 days date dynamically
today = datetime.today()
last_week = today - timedelta(days=7)
from_date = last_week.strftime('%Y-%m-%d')

# 🌐 Build API URL
url = f"https://newsapi.org/v2/everything?q={topic}&from={from_date}&sortBy=publishedAt&apiKey={API_KEY}"

print("\nFetching news from:")
print(url)

# 🚀 Make API request
response = requests.get(url)
data = response.json()

# ⚠️ Handle API errors properly
if data.get("status") != "ok":
    print("\n❌ Error:", data.get("message"))
else:
    articles = data.get("articles", [])

    if not articles:
        print("\n⚠️ No articles found for this topic.")
    else:
        print(f"\n📰 Top {len(articles)} articles:\n")

        for i, article in enumerate(articles[:10], start=1):  # show top 10
            title = article.get("title", "No Title")
            source = article.get("source", {}).get("name", "Unknown Source")
            url = article.get("url", "")

            print(f"{i}. {title}")
            print(f"   Source: {source}")
            print(f"   Link: {url}\n")