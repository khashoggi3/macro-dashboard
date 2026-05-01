"""
جلب بيانات السوق السعودي
تاسي + قطاعات + أسهم محورية
"""
import yfinance as yf
import pandas as pd
import streamlit as st


# مؤشرات السوق السعودي
SAUDI_INDICES = {
    "TASI": {"symbol": "^TASI.SR", "name": "مؤشر تاسي العام"},
    "MT30": {"symbol": "^MT30.SR", "name": "مؤشر MT30"},
}

# الأسهم المحورية حسب القطاع
SAUDI_STOCKS = {
    "energy": {
        "name": "الطاقة",
        "stocks": {
            "2222.SR": "أرامكو السعودية",
            "2030.SR": "سابك للأغذية",
            "2381.SR": "الحفر العربية",
        }
    },
    "petrochemicals": {
        "name": "البتروكيماويات",
        "stocks": {
            "2010.SR": "سابك",
            "2020.SR": "سابك للمغذيات الزراعية",
            "2350.SR": "كيان",
            "2310.SR": "سبكيم",
        }
    },
    "banks": {
        "name": "البنوك",
        "stocks": {
            "1180.SR": "الأهلي السعودي",
            "1120.SR": "الراجحي",
            "1050.SR": "البنك السعودي الفرنسي",
            "1010.SR": "الرياض",
            "1140.SR": "البلاد",
            "1150.SR": "الإنماء",
        }
    },
    "telecom": {
        "name": "الاتصالات",
        "stocks": {
            "7010.SR": "STC",
            "7020.SR": "موبايلي",
            "7030.SR": "زين",
        }
    },
    "real_estate": {
        "name": "العقار",
        "stocks": {
            "4020.SR": "العقارية",
            "4090.SR": "طيبة",
            "4250.SR": "جبل عمر",
            "4300.SR": "دار الأركان",
        }
    },
    "retail": {
        "name": "التجزئة",
        "stocks": {
            "4001.SR": "أسواق المزرعة",
            "4006.SR": "أسواق المملكة",
            "4240.SR": "الحكير",
        }
    },
    "materials": {
        "name": "مواد البناء",
        "stocks": {
            "3030.SR": "أسمنت السعودية",
            "3040.SR": "أسمنت القصيم",
            "3010.SR": "أسمنت العربية",
        }
    },
}


@st.cache_data(ttl=300)
def fetch_saudi_indices(period: str = "1y") -> dict:
    """جلب مؤشرات السوق السعودي"""
    results = {}
    for key, info in SAUDI_INDICES.items():
        try:
            ticker = yf.Ticker(info["symbol"])
            df = ticker.history(period=period)
            if not df.empty:
                df.index = df.index.tz_localize(None)
                results[key] = {
                    "data": df,
                    "name": info["name"],
                    "current": df["Close"].iloc[-1],
                    "change_1d": ((df["Close"].iloc[-1] / df["Close"].iloc[-2]) - 1) * 100 if len(df) > 1 else 0,
                    "change_ytd": ((df["Close"].iloc[-1] / df["Close"].iloc[0]) - 1) * 100,
                }
        except Exception as e:
            st.warning(f"فشل جلب {key}: {e}")
    return results


@st.cache_data(ttl=300)
def fetch_sector_data(sector_key: str, period: str = "1y") -> pd.DataFrame:
    """جلب بيانات قطاع كامل"""
    if sector_key not in SAUDI_STOCKS:
        return pd.DataFrame()

    sector = SAUDI_STOCKS[sector_key]
    rows = []
    for symbol, name in sector["stocks"].items():
        try:
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=period)
            if df.empty:
                continue
            current = df["Close"].iloc[-1]
            rows.append({
                "السهم": name,
                "الرمز": symbol.replace(".SR", ""),
                "السعر": round(current, 2),
                "تغير يومي %": round(((df["Close"].iloc[-1] / df["Close"].iloc[-2]) - 1) * 100, 2) if len(df) > 1 else 0,
                "تغير شهري %": round(((df["Close"].iloc[-1] / df["Close"].iloc[-21]) - 1) * 100, 2) if len(df) > 21 else 0,
                "تغير سنوي %": round(((df["Close"].iloc[-1] / df["Close"].iloc[0]) - 1) * 100, 2),
                "حجم التداول": int(df["Volume"].iloc[-1]) if "Volume" in df else 0,
            })
        except Exception:
            continue
    return pd.DataFrame(rows)


@st.cache_data(ttl=300)
def fetch_stock_history(symbol: str, period: str = "1y") -> pd.DataFrame:
    """تاريخ سهم محدد"""
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period)
        if not df.empty:
            df.index = df.index.tz_localize(None)
        return df
    except Exception:
        return pd.DataFrame()
