import sqlite3

def analyze_btc():
    conn = sqlite3.connect('bitcoin_tracker.db')
    cursor = conn.cursor()

    # Fetch all price data from the database
    cursor.execute("SELECT price FROM btc_price")
    prices = [row[0] for row in cursor.fetchall()]

    if not prices:
        print("No data collected yet. Please wait a few minutes...")
        return

    max_p = max(prices)
    min_p = min(prices)
    avg_p = sum(prices) / len(prices)
    count = len(prices)

    print("-" * 30)
    print(f"📊 BITCOIN REPORT (Kortrijk Time)")
    print("-" * 30)
    print(f"🔹 Total Records: {count}")
    print(f"📈 Highest Price: ${max_p:,.2f}")
    print(f"📉 Lowest Price:  ${min_p:,.2f}")
    print(f"⚖️ Average Price: ${avg_p:,.2f}")
    print("-" * 30)
    
    conn.close()

if __name__ == "__main__":
    analyze_btc()

