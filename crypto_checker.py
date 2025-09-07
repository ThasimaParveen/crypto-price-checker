import requests
import pandas as pd
from datetime import datetime
import time

# API Endpoint (CoinGecko)
API_URL = "https://api.coingecko.com/api/v3/simple/price"

# List of cryptocurrencies to track
CRYPTO_LIST = ["bitcoin", "ethereum", "dogecoin", "solana"]

def fetch_prices():
    """Fetch live prices from CoinGecko API"""
    try:
        params = {
            "ids": ",".join(CRYPTO_LIST),
            "vs_currencies": "usd"
        }
        response = requests.get(API_URL, params=params)
        data = response.json()
        return data
    except Exception as e:
        print("❌ Error fetching data:", e)
        return None

def save_to_csv(prices):
    """Save prices to CSV file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    records = []

    for coin in CRYPTO_LIST:
        records.append({
            "Timestamp": timestamp,
            "Cryptocurrency": coin.capitalize(),
            "Price (USD)": prices[coin]["usd"]
        })

    # Convert to DataFrame
    df = pd.DataFrame(records)

    # Append to CSV or create if it doesn't exist
    try:
        existing_df = pd.read_csv("prices.csv")
        df = pd.concat([existing_df, df], ignore_index=True)
    except FileNotFoundError:
        pass

    df.to_csv("prices.csv", index=False)
    print(f"✅ Prices saved to prices.csv at {timestamp}")

def main():
    while True:
        prices = fetch_prices()
        if prices:
            for coin in CRYPTO_LIST:
                print(f"{coin.capitalize()}: ${prices[coin]['usd']}")
            save_to_csv(prices)
        else:
            print("⚠️ Failed to fetch prices")
        
        # Fetch prices every 10 seconds
        time.sleep(10)

if __name__ == "__main__":
    main()
