import requests
import argparse
from tabulate import tabulate
from dotenv import load_dotenv
import os

load_dotenv()  # Load API key from .env
API_KEY = os.getenv("CURRENCY_API_KEY")
API_URL = "https://api.currencyfreaks.com/v2.0/rates/latest"

def fetch_rate(base: str, target: str):
    try:
        response = requests.get(API_URL, params={
            "apikey": API_KEY,
            "base": base.upper(),
            "symbols": target.upper()
        })
        response.raise_for_status()
        data = response.json()
        if "rates" in data and target.upper() in data["rates"]:
            return float(data["rates"][target.upper()])
        else:
            return None
    except Exception as e:
        print("Error fetching exchange rate:", e)
        return None

def display_rate(base, target, rate):
    if rate is None:
        print(f"Rate not found for {base.upper()} -> {target.upper()}")
        return
    table = [[base.upper(), target.upper(), rate]]
    print(tabulate(table, headers=["Base", "Target", "Rate"], tablefmt="fancy_grid"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Dollar / Currency Rate Tracker CLI")
    parser.add_argument("--base", type=str, default="USD", help="Base currency (USD)")
    parser.add_argument("--target", type=str, required=True, help="Target currency (PKR, EUR...)")
    args = parser.parse_args()

    rate = fetch_rate(args.base, args.target)
    display_rate(args.base, args.target, rate)
