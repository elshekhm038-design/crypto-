import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Crypto Liquidity Dashboard", layout="wide")

st.title("💧 Top 20 Most Liquid Cryptos (Manual Refresh)")

# زر التحديث
if st.button("🔄 Update Data"):
    try:
        url = "https://api.binance.com/api/v3/ticker/24hr"
        data = requests.get(url).json()
        filtered = [d for d in data if isinstance(d.get('symbol'), str) and d['symbol'].endswith('USDT')]
        df = pd.DataFrame(filtered)
        df["quoteVolume"] = pd.to_numeric(df["quoteVolume"], errors="coerce")
        df = df.sort_values("quoteVolume", ascending=False).head(20)
        df = df[["symbol", "lastPrice", "quoteVolume", "priceChangePercent"]]
        df.columns = ["Symbol", "Last Price", "Quote Volume (USDT)", "Change (%)"]
        st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error(f"Error fetching data: {e}")
else:
    st.info("اضغط زر التحديث للحصول على أحدث بيانات السيولة")
