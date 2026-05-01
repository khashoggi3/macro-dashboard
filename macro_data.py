"""
جلب بيانات الماكرو العالمية من Yahoo Finance
DXY, US10Y, Gold, Oil, S&P, Bitcoin, VIX
"""
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import streamlit as st


# الأصول الأساسية للماكرو العالمي
MACRO_TICKERS = {
    "DXY": {"symbol": "DX-Y.NYB", "name": "مؤشر الدولار", "category": "currency"},
    "US10Y": {"symbol": "^TNX", "name": "سندات أمريكية 10 سنوات", "category": "bonds"},
    "US02Y": {"symbol": "^IRX", "name": "سندات أمريكية 2 سنة", "category": "bonds"},
    "GOLD": {"symbol": "GC=F", "name": "الذهب", "category": "commodity"},
    "SILVER": {"symbol": "SI=F", "name": "الفضة", "category": "commodity"},
    "OIL_BRENT": {"symbol": "BZ=F", "name": "نفط برنت", "category": "commodity"},
    "OIL_WTI": {"symbol": "CL=F", "name": "نفط WTI", "category": "commodity"},
    "SP500": {"symbol": "^GSPC", "name": "S&P 500", "category": "equity"},
    "NASDAQ": {"symbol": "^IXIC", "name": "ناسداك", "category": "equity"},
    "DOW": {"symbol": "^DJI", "name": "داو جونز", "category": "equity"},
    "VIX": {"symbol": "^VIX", "name": "مؤشر الخوف VIX", "category": "volatility"},
    "BTC": {"symbol": "BTC-USD", "name": "بيتكوين", "category": "crypto"},
    "COPPER": {"symbol": "HG=F", "name": "النحاس", "category": "commodity"},
    "EURUSD": {"symbol": "EURUSD=X", "name": "يورو/دولار", "category": "currency"},
}


@st.cache_data(ttl=300)  # كاش 5 دقائق
def fetch_ticker_data(symbol: str, period: str = "1y") -> pd.DataFrame:
    """جلب بيانات تيكر واحد"""
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period)
        if df.empty:
            return pd.DataFrame()
        df.index = df.index.tz_localize(None)
        return df
    except Exception as e:
        st.error(f"فشل جلب {symbol}: {e}")
        return pd.DataFrame()


@st.cache_data(ttl=300)
def fetch_all_macro(period: str = "1y") -> dict:
    """جلب كل بيانات الماكرو"""
    results = {}
    for key, info in MACRO_TICKERS.items():
        df = fetch_ticker_data(info["symbol"], period)
        if not df.empty:
            results[key] = {
                "data": df,
                "name": info["name"],
                "symbol": info["symbol"],
                "category": info["category"],
                "current": df["Close"].iloc[-1],
                "change_1d": ((df["Close"].iloc[-1] / df["Close"].iloc[-2]) - 1) * 100 if len(df) > 1 else 0,
                "change_1w": ((df["Close"].iloc[-1] / df["Close"].iloc[-5]) - 1) * 100 if len(df) > 5 else 0,
                "change_1m": ((df["Close"].iloc[-1] / df["Close"].iloc[-21]) - 1) * 100 if len(df) > 21 else 0,
                "change_ytd": ((df["Close"].iloc[-1] / df["Close"].iloc[0]) - 1) * 100,
            }
    return results


def get_summary_table(macro_data: dict) -> pd.DataFrame:
    """جدول ملخص لكل الأصول"""
    rows = []
    for key, info in macro_data.items():
        rows.append({
            "الأصل": info["name"],
            "الرمز": key,
            "السعر": round(info["current"], 2),
            "تغير يومي %": round(info["change_1d"], 2),
            "تغير أسبوعي %": round(info["change_1w"], 2),
            "تغير شهري %": round(info["change_1m"], 2),
            "تغير سنوي %": round(info["change_ytd"], 2),
            "الفئة": info["category"],
        })
    return pd.DataFrame(rows)
