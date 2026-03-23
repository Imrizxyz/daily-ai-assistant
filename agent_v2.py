import requests

weather_key = "your_key"
news_key = "your_key"

city = input("Enter city: ")
topic = input("Enter news topic: ")

print("\n===== DAILY AI ASSISTANT =====\n")

# Weather
weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_key}&units=metric"
weather_data = requests.get(weather_url).json()

if "main" in weather_data:
    temp = weather_data["main"]["temp"]
    print(f"🌤 Weather in {city}: {temp}°C")
else:
    print("❌ Weather data not found")

# News
news_url = f"https://newsapi.org/v2/everything?q={topic}&apiKey={news_key}"
news_data = requests.get(news_url).json()

print("\n📰 Top News:")
if news_data["status"] == "ok":
    for i, article in enumerate(news_data["articles"][:3], start=1):
        print(f"{i}. {article['title']}")
else:
    print("❌ News not available")

# Crypto (multiple)
crypto_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
crypto_data = requests.get(crypto_url).json()

print("\n💰 Crypto Prices:")
print("Bitcoin:", crypto_data["bitcoin"]["usd"], "USD")
print("Ethereum:", crypto_data["ethereum"]["usd"], "USD")
