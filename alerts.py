import sqlite3

def check_alerts():
    conn = sqlite3.connect('crypto_portfolio.db')
    cursor = conn.cursor()

    # Get the latest recorded Ethereum price
    cursor.execute("SELECT coin, price FROM prices WHERE coin='ETH' ORDER BY timestamp DESC LIMIT 1")
    row = cursor.fetchone()

    if row:
        coin, price = row
        threshold = 2000  # Price threshold to monitor

        print(f"🔍 Monitoring {coin}... Current Price: ${price:,.2f}")

        if price > threshold:
            print(f"🚨 ALERT! {coin} has passed {threshold}! Current Price: ${price:,.2f}")
        else:
            print(f"✅ {coin} is still below {threshold}. Current Price: ${price:,.2f}")
    else:
        print("No data collected yet.")

    conn.close()

if __name__ == "__main__":
    check_alerts()

