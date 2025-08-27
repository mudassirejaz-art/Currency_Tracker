import requests
import argparse
import pandas as pd
from tabulate import tabulate

API_URL = "https://api.coingecko.com/api/v3/coins/markets"

def fetch_coin_data(coin: str, currency: str = "usd"):
    params = {
        "vs_currency": currency,
        "ids": coin.lower()
    }
    response = requests.get(API_URL, params=params)
    if response.status_code != 200:
        print("Error fetching data.")
        return None
    return response.json()

def display_coin_data(data):
    if not data:
        return
    df = pd.DataFrame(data)
    df = df[['id', 'current_price', 'price_change_percentage_24h', 'market_cap']]
    print(tabulate(df, headers='keys', tablefmt='fancy_grid', showindex=False))

def save_to_csv(data, filename="crypto_report.csv"):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Saved report as {filename}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Crypto Price Tracker CLI")
    parser.add_argument("--coin", type=str, required=True, help="Coin ID (bitcoin, ethereum...)")
    parser.add_argument("--currency", type=str, default="usd", help="Currency (usd, eur...)")
    parser.add_argument("--save", action="store_true", help="Save report to CSV")
    args = parser.parse_args()

    data = fetch_coin_data(args.coin, args.currency)
    display_coin_data(data)
    if args.save:
        save_to_csv(data)
