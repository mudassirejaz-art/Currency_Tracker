# Currency Tracker CLI 💵🚀

This repository contains **advanced CLI tools** to track live cryptocurrency prices and currency exchange rates.
Built with Python, fully production-ready, and secure using `.env` for API keys.

---

## Projects Included ✅

### 1️⃣ Crypto Price Tracker CLI

Fetch live cryptocurrency prices using the **CoinGecko API**.

**Features:**

* Get current price, 24h price change %, market cap
* CLI arguments for coin (`--coin`) and currency (`--currency`)
* Option to export report as CSV
* Clean table output in terminal

**Usage:**

```bash
python src/crypto_tracker.py --coin bitcoin --currency usd
python src/crypto_tracker.py --coin ethereum --currency eur --save
```

**Example Output:**
![Crypto Price CLI Screenshot](screenshots/crypto_cli.png)

```
╒═════════╤═════════════════╤═══════════════════════════════╤═══════════════╕
│ id      │ current_price   │ price_change_percentage_24h     │ market_cap    │
╞═════════╪═════════════════╪═══════════════════════════════╪═══════════════╡
│ bitcoin │ 112375          │ 0.98544                         │ 2236289860856 │
╘═════════╧═════════════════╧═══════════════════════════════╧═══════════════╛
```

---

### 2️⃣ Dollar Rate Tracker CLI

Fetch live exchange rates using **CurrencyFreaks API**.

**Features:**

* Live USD → PKR, USD → EUR, or any base → target
* CLI arguments: `--base` and `--target`
* Environment variable for API key (`.env`)
* Fancy table output in terminal

**Usage:**

```bash
python src/dollar_tracker.py --target PKR
python src/dollar_tracker.py --base USD --target EUR
```

**Example Output:**
![Dollar Rate CLI Screenshot](screenshots/dollar_cli.png)

```
╒════════╤══════════╤═════════╕
│ Base   │ Target   │ Rate    │
╞════════╪══════════╪═════════╡
│ USD    │ PKR      │ 282.791 │
╘════════╧══════════╧═════════╛
```

---

## Installation 💻

1. Clone the repository

```bash
git clone https://github.com/mudassirejaz-art/Currency_Tracker.git
cd Currency_Tracker
```

2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Add `.env` file for CurrencyFreaks API key:

```
CURRENCY_API_KEY=your_api_key_here
```

---

## Screenshots 📸
<img width="1366" height="713" alt="curancy " src="https://github.com/user-attachments/assets/6f4e9c22-6a4c-43c8-90af-0d723dfb16c6" />

* Name them as:

  * `crypto_cli.png` → Crypto Price Tracker CLI
  * `dollar_cli.png` → Dollar Rate Tracker CLI

---

## Tech Stack ⚡

* Python 3.10+
* `requests` for API calls
* `argparse` for CLI arguments
* `tabulate` for table formatting
* `.env` for secure API key management

---

## Author ✍️

[Mudassir Ejaz](https://github.com/mudassirejaz-art)
