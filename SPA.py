import pandas as pd
import matplotlib.pyplot as plt


def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=period, min_periods=period).mean()
    avg_loss = loss.rolling(window=period, min_periods=period).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

def plot_price_and_volume(filename):
    columns = ["Date", "Close", "High", "Low", "Open", "Volume"]
    df = pd.read_csv(filename, skiprows=3, names=columns)

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    df["Volume"] = pd.to_numeric(df["Volume"], errors="coerce")
    df.set_index("Date", inplace=True)

    df = df[df["Close"].notna() & df["Volume"].notna()]

    df["RSI"] = calculate_rsi(df["Close"])

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 10), sharex=True)

    # Price plot
    ax1.plot(df.index, df["Close"], color="red", label="Close Price")
    ax1.set_title("AAPL Close Price")
    ax1.set_ylabel("Price")
    ax2.set_xlabel("Date")
    ax1.grid(True)
    ax1.legend()

    # Volume plot
    ax2.plot(df.index, df["Volume"], color="purple", label="Volume")
    ax2.set_title("AAPL Volume")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Volume")
    ax2.grid(True)
    ax2.legend()

    # RSI plot (under Volume)
    ax3.plot(df.index, df["RSI"], label="RSI", color="blue")
    ax3.axhline(70, color='red', linestyle='--', alpha=0.5)
    ax3.axhline(30, color='green', linestyle='--', alpha=0.5)
    ax3.set_title("RSI (Relative Strength Index)")
    ax3.set_ylabel("RSI")
    ax3.set_xlabel("Date")
    ax3.grid(True)
    ax3.legend()

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    filename = input("Enter CSV file name: ")
    plot_price_and_volume(filename)
