import requests
# API keys
weather_key = "your_key"
news_key = "your_key"

city = input("Enter city: ")
topic = input("Enter news topic: ")

# Weather
weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_key}&units=metric"
weather_data = requests.get(weather_url).json()

# News
news_url = f"https://newsapi.org/v2/everything?q={topic}&apiKey={news_key}"
news_data = requests.get(news_url).json()

# Crypto
crypto_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
crypto_data = requests.get(crypto_url).json()

print("\n===== DAILY INFO =====")

# Weather output
if "main" in weather_data:
    print(f"\nWeather in {city}: {weather_data['main']['temp']}°C")

# News output
print("\nTop News:")
for article in news_data["articles"][:3]:
    print("-", article["title"])

# Crypto output
print("\nBitcoin Price:", crypto_data["bitcoin"]["usd"], "USD")
