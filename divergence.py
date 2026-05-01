"""
حسابات Divergence والعلاقات بين الأصول
- الذهب vs الدولار (يجب أن يكونا معاكسين)
- النفط vs S&P 500
- العائد على السندات vs الذهب
- Bitcoin vs Gold (Risk On vs Risk Off)
- VIX vs S&P (الخوف vs السوق)
- Tasi vs Brent (الاقتصاد السعودي vs النفط)
"""
import pandas as pd
import numpy as np


# علاقات Divergence المهمة
DIVERGENCE_PAIRS = [
    {
        "id": "gold_dxy",
        "asset_a": "GOLD",
        "asset_b": "DXY",
        "name": "الذهب vs الدولار",
        "expected": "negative",
        "description": "تاريخياً علاقة عكسية. تباعد إيجابي = ضعف هيكلي للدولار"
    },
    {
        "id": "oil_sp500",
        "asset_a": "OIL_BRENT",
        "asset_b": "SP500",
        "name": "النفط vs S&P 500",
        "expected": "positive",
        "description": "النمو الاقتصادي يدفع الاثنين. تباعد سلبي = ركود قادم"
    },
    {
        "id": "us10y_gold",
        "asset_a": "US10Y",
        "asset_b": "GOLD",
        "name": "العائد الحقيقي vs الذهب",
        "expected": "negative",
        "description": "ارتفاع العائدات الحقيقية يضعف الذهب عادة"
    },
    {
        "id": "btc_gold",
        "asset_a": "BTC",
        "asset_b": "GOLD",
        "name": "بيتكوين vs الذهب",
        "expected": "neutral",
        "description": "كلاهما تحوط. أيهما يتفوق يكشف نفسية السوق"
    },
    {
        "id": "vix_sp500",
        "asset_a": "VIX",
        "asset_b": "SP500",
        "name": "VIX vs S&P 500",
        "expected": "negative",
        "description": "ارتفاع VIX مع ارتفاع السوق = تحذير"
    },
    {
        "id": "copper_gold",
        "asset_a": "COPPER",
        "asset_b": "GOLD",
        "name": "النحاس vs الذهب",
        "expected": "neutral",
        "description": "نسبة النحاس/الذهب مؤشر مهم للنمو الصناعي vs الخوف"
    },
]


def normalize_series(series: pd.Series) -> pd.Series:
    """تطبيع السلسلة لتبدأ من 100"""
    if series.empty:
        return series
    return (series / series.iloc[0]) * 100


def calculate_correlation(df_a: pd.DataFrame, df_b: pd.DataFrame, window: int = 30) -> pd.Series:
    """ارتباط متحرك بين أصلين"""
    if df_a.empty or df_b.empty:
        return pd.Series()

    merged = pd.merge(
        df_a["Close"].rename("a"),
        df_b["Close"].rename("b"),
        left_index=True, right_index=True, how="inner"
    )
    if len(merged) < window:
        return pd.Series()

    returns_a = merged["a"].pct_change()
    returns_b = merged["b"].pct_change()
    return returns_a.rolling(window).corr(returns_b)


def detect_divergence(df_a: pd.DataFrame, df_b: pd.DataFrame, window: int = 30) -> dict:
    """كشف Divergence بين أصلين"""
    if df_a.empty or df_b.empty:
        return {"status": "no_data"}

    merged = pd.merge(
        df_a["Close"].rename("a"),
        df_b["Close"].rename("b"),
        left_index=True, right_index=True, how="inner"
    )
    if len(merged) < window * 2:
        return {"status": "insufficient_data"}

    # تطبيع الأسعار
    norm_a = normalize_series(merged["a"].tail(window * 2))
    norm_b = normalize_series(merged["b"].tail(window * 2))

    # حركة الفترة الأخيرة
    recent_a = (norm_a.iloc[-1] / norm_a.iloc[-window]) - 1
    recent_b = (norm_b.iloc[-1] / norm_b.iloc[-window]) - 1

    # الارتباط الحالي
    correlation = calculate_correlation(df_a, df_b, window)
    current_corr = correlation.iloc[-1] if not correlation.empty else 0

    # كشف الـ divergence
    divergence_strength = abs(recent_a - recent_b) * 100

    return {
        "status": "ok",
        "asset_a_change": recent_a * 100,
        "asset_b_change": recent_b * 100,
        "current_correlation": current_corr,
        "divergence_strength": divergence_strength,
        "norm_a": norm_a,
        "norm_b": norm_b,
    }


def calculate_relative_strength(df_a: pd.DataFrame, df_b: pd.DataFrame) -> pd.Series:
    """نسبة قوة نسبية بين أصلين"""
    if df_a.empty or df_b.empty:
        return pd.Series()
    merged = pd.merge(
        df_a["Close"].rename("a"),
        df_b["Close"].rename("b"),
        left_index=True, right_index=True, how="inner"
    )
    return merged["a"] / merged["b"]


def get_divergence_signals(macro_data: dict) -> list:
    """تحليل كل أزواج الـ divergence"""
    signals = []
    for pair in DIVERGENCE_PAIRS:
        if pair["asset_a"] not in macro_data or pair["asset_b"] not in macro_data:
            continue

        df_a = macro_data[pair["asset_a"]]["data"]
        df_b = macro_data[pair["asset_b"]]["data"]

        result = detect_divergence(df_a, df_b)
        if result["status"] != "ok":
            continue

        # تقييم الإشارة
        signal_strength = "ضعيفة"
        if result["divergence_strength"] > 10:
            signal_strength = "قوية"
        elif result["divergence_strength"] > 5:
            signal_strength = "متوسطة"

        signals.append({
            **pair,
            "result": result,
            "signal_strength": signal_strength,
        })

    return signals
