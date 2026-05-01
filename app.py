"""
Macro Investment Dashboard
داشبورد الاستثمار الماكرو — للسوق السعودي والاقتصاد العالمي
بُني لـ صلاح خاشقجي / Tamara Capital
"""
import streamlit as st
import pandas as pd
from datetime import datetime

from macro_data import fetch_all_macro, get_summary_table, MACRO_TICKERS
from saudi_data import (
    fetch_saudi_indices, fetch_sector_data, fetch_stock_history, SAUDI_STOCKS
)
from divergence import get_divergence_signals, calculate_correlation, calculate_relative_strength
from sama_cma import SAMA_REPORTS, CMA_REPORTS, TADAWUL_RESOURCES, KEY_INDICATORS_LINKS
from charts import (
    create_price_chart, create_candlestick, create_divergence_chart,
    create_correlation_chart, create_heatmap, create_relative_strength_chart, COLORS
)
from cards import metric_card, signal_card, info_card


# ============================================
# إعدادات الصفحة
# ============================================
st.set_page_config(
    page_title="Macro Dashboard | صلاح خاشقجي",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .main { background-color: #0E1117; }
    .stMetric { background-color: #1A1F2E; padding: 12px; border-radius: 8px; }
    h1, h2, h3 { color: #FFD700 !important; }
    .stTabs [data-baseweb="tab-list"] { gap: 4px; }
    .stTabs [data-baseweb="tab"] {
        background-color: #1A1F2E;
        border-radius: 8px;
        color: #E5E7EB;
        padding: 12px 24px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FFD70020;
        color: #FFD700;
    }
    [data-testid="stSidebar"] { background-color: #0A0E14; }
</style>
""", unsafe_allow_html=True)


# ============================================
# الشريط الجانبي
# ============================================
with st.sidebar:
    st.markdown("# 📊 Macro Dashboard")
    st.markdown("##### ماكينة الاستثمار الماكرو")
    st.markdown("---")

    period = st.selectbox(
        "الفترة الزمنية",
        ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
        index=3,
        format_func=lambda x: {
            "1mo": "شهر", "3mo": "3 أشهر", "6mo": "6 أشهر",
            "1y": "سنة", "2y": "سنتين", "5y": "5 سنوات"
        }[x]
    )

    st.markdown("---")
    if st.button("🔄 تحديث البيانات", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.markdown(f"<div style='color:#6B7280; font-size:12px; margin-top:20px;'>آخر تحديث: {datetime.now().strftime('%H:%M:%S')}</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("##### 🎯 الهدف 2026")
    st.markdown("**عائد +40%** عبر فهم Global Reset")


# ============================================
# الترويسة
# ============================================
col_h1, col_h2 = st.columns([3, 1])
with col_h1:
    st.markdown("# 📊 Macro Investment Dashboard")
    st.markdown("##### الاقتصاد الكلي + السوق السعودي + إشارات Divergence")
with col_h2:
    st.markdown(f"<div style='text-align: left; padding: 12px; background: #1A1F2E; border-radius: 8px; margin-top: 20px;'>"
                f"<div style='color:#6B7280; font-size:12px;'>التاريخ</div>"
                f"<div style='color:#FFD700; font-size:18px; font-weight:600;'>{datetime.now().strftime('%Y-%m-%d')}</div>"
                f"</div>", unsafe_allow_html=True)


# ============================================
# جلب البيانات
# ============================================
with st.spinner("جاري جلب بيانات السوق..."):
    macro_data = fetch_all_macro(period)
    saudi_indices = fetch_saudi_indices(period)


# ============================================
# Tabs
# ============================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🌍 الماكرو العالمي",
    "🇸🇦 السوق السعودي",
    "⚡ إشارات Divergence",
    "📰 SAMA & CMA",
    "🎯 Watchlist"
])


# ============================================
# Tab 1: الماكرو العالمي
# ============================================
with tab1:
    st.markdown("### المؤشرات الرئيسية")

    if macro_data:
        cols = st.columns(4)
        primary_keys = ["DXY", "US10Y", "GOLD", "OIL_BRENT"]
        for i, key in enumerate(primary_keys):
            if key in macro_data:
                with cols[i]:
                    metric_card(
                        macro_data[key]["name"],
                        macro_data[key]["current"],
                        macro_data[key]["change_1d"]
                    )

        cols2 = st.columns(4)
        secondary_keys = ["SP500", "VIX", "BTC", "COPPER"]
        for i, key in enumerate(secondary_keys):
            if key in macro_data:
                with cols2[i]:
                    metric_card(
                        macro_data[key]["name"],
                        macro_data[key]["current"],
                        macro_data[key]["change_1d"]
                    )

        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            if "DXY" in macro_data:
                st.plotly_chart(
                    create_price_chart(macro_data["DXY"]["data"], "مؤشر الدولار DXY"),
                    use_container_width=True
                )
            if "GOLD" in macro_data:
                st.plotly_chart(
                    create_price_chart(macro_data["GOLD"]["data"], "الذهب", color=COLORS["primary"]),
                    use_container_width=True
                )
        with col2:
            if "OIL_BRENT" in macro_data:
                st.plotly_chart(
                    create_price_chart(macro_data["OIL_BRENT"]["data"], "نفط برنت", color=COLORS["danger"]),
                    use_container_width=True
                )
            if "US10Y" in macro_data:
                st.plotly_chart(
                    create_price_chart(macro_data["US10Y"]["data"], "العائد 10 سنوات", color=COLORS["blue"]),
                    use_container_width=True
                )

        st.markdown("---")

        period_choice = st.radio(
            "خريطة الأداء",
            ["change_1d", "change_1w", "change_1m", "change_ytd"],
            format_func=lambda x: {
                "change_1d": "يومي",
                "change_1w": "أسبوعي",
                "change_1m": "شهري",
                "change_ytd": "منذ بداية السنة"
            }[x],
            horizontal=True
        )
        st.plotly_chart(create_heatmap(macro_data, period_choice), use_container_width=True)

        st.markdown("---")
        st.markdown("### الجدول الكامل")
        st.dataframe(
            get_summary_table(macro_data),
            use_container_width=True,
            hide_index=True,
        )


# ============================================
# Tab 2: السوق السعودي
# ============================================
with tab2:
    st.markdown("### 🇸🇦 السوق السعودي")

    if saudi_indices:
        cols = st.columns(len(saudi_indices))
        for i, (key, info) in enumerate(saudi_indices.items()):
            with cols[i]:
                metric_card(info["name"], info["current"], info["change_1d"])

        if "TASI" in saudi_indices:
            st.plotly_chart(
                create_candlestick(saudi_indices["TASI"]["data"], "مؤشر تاسي"),
                use_container_width=True
            )
    else:
        st.warning("تعذر جلب بيانات المؤشرات السعودية. قد يكون هناك تأخير في Yahoo Finance.")

    st.markdown("---")
    st.markdown("### 🏢 القطاعات والأسهم")

    sector_choice = st.selectbox(
        "اختر القطاع",
        list(SAUDI_STOCKS.keys()),
        format_func=lambda x: SAUDI_STOCKS[x]["name"]
    )

    sector_df = fetch_sector_data(sector_choice, period)
    if not sector_df.empty:
        st.dataframe(sector_df, use_container_width=True, hide_index=True)

        st.markdown("#### الأداء النسبي للقطاع")
        import plotly.graph_objects as go
        fig = go.Figure()
        for symbol in SAUDI_STOCKS[sector_choice]["stocks"].keys():
            df = fetch_stock_history(symbol, period)
            if not df.empty:
                normalized = (df["Close"] / df["Close"].iloc[0]) * 100
                fig.add_trace(go.Scatter(
                    x=normalized.index, y=normalized.values,
                    name=SAUDI_STOCKS[sector_choice]["stocks"][symbol],
                    mode="lines"
                ))
        fig.update_layout(
            template="plotly_dark", height=400,
            plot_bgcolor=COLORS["bg"], paper_bgcolor=COLORS["bg"],
            margin=dict(l=10, r=10, t=40, b=10),
            legend=dict(orientation="h", yanchor="bottom", y=-0.3)
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning(f"تعذر جلب بيانات قطاع {SAUDI_STOCKS[sector_choice]['name']}")


# ============================================
# Tab 3: إشارات Divergence
# ============================================
with tab3:
    st.markdown("### ⚡ إشارات Divergence")
    st.markdown("##### تحليل العلاقات بين الأصول وكشف التباعدات المهمة")

    info_card(
        "ما هي الإشارة؟",
        "Divergence = تباعد بين أصلين كانا يتحركان معاً (أو معاكسين) ثم انفصلا. "
        "هذه التباعدات تكشف تحولات هيكلية في النظام المالي العالمي قبل أن تظهر للسوق العام.",
        icon="💡"
    )

    if macro_data:
        signals = get_divergence_signals(macro_data)
        signals = sorted(signals, key=lambda x: x["result"]["divergence_strength"], reverse=True)

        for sig in signals:
            signal_card(
                sig["name"],
                sig["signal_strength"],
                sig["result"]["divergence_strength"],
                sig["result"]["current_correlation"],
                sig["description"]
            )

            with st.expander(f"📊 تفاصيل: {sig['name']}"):
                col1, col2 = st.columns([2, 1])
                with col1:
                    fig = create_divergence_chart(
                        sig["result"]["norm_a"],
                        sig["result"]["norm_b"],
                        macro_data[sig["asset_a"]]["name"],
                        macro_data[sig["asset_b"]]["name"],
                    )
                    st.plotly_chart(fig, use_container_width=True)
                with col2:
                    df_a = macro_data[sig["asset_a"]]["data"]
                    df_b = macro_data[sig["asset_b"]]["data"]
                    corr = calculate_correlation(df_a, df_b, 30)
                    if not corr.empty:
                        st.plotly_chart(
                            create_correlation_chart(corr, "ارتباط متحرك (30 يوم)"),
                            use_container_width=True
                        )

                rs = calculate_relative_strength(df_a, df_b)
                if not rs.empty:
                    st.plotly_chart(
                        create_relative_strength_chart(
                            rs,
                            macro_data[sig["asset_a"]]["name"],
                            macro_data[sig["asset_b"]]["name"]
                        ),
                        use_container_width=True
                    )


# ============================================
# Tab 4: SAMA & CMA
# ============================================
with tab4:
    st.markdown("### 📰 تقارير ومصادر رسمية")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🏦 SAMA — البنك المركزي السعودي")
        for key, report in SAMA_REPORTS.items():
            st.markdown(f"""
            <div style="background:#1A1F2E; border:1px solid #2A2F3E; border-radius:8px;
                        padding:12px; margin-bottom:8px; direction:rtl; text-align:right;">
                <div style="color:#FFD700; font-weight:600; margin-bottom:4px;">
                    <a href="{report['url']}" target="_blank" style="color:#FFD700; text-decoration:none;">
                        {report['name']} ↗
                    </a>
                </div>
                <div style="color:#9CA3AF; font-size:13px; margin-bottom:4px;">{report['description']}</div>
                <div style="color:#6B7280; font-size:12px;">📅 {report['frequency']}</div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("#### 📊 CMA — هيئة السوق المالية")
        for key, report in CMA_REPORTS.items():
            st.markdown(f"""
            <div style="background:#1A1F2E; border:1px solid #2A2F3E; border-radius:8px;
                        padding:12px; margin-bottom:8px; direction:rtl; text-align:right;">
                <div style="color:#FFD700; font-weight:600; margin-bottom:4px;">
                    <a href="{report['url']}" target="_blank" style="color:#FFD700; text-decoration:none;">
                        {report['name']} ↗
                    </a>
                </div>
                <div style="color:#9CA3AF; font-size:13px; margin-bottom:4px;">{report['description']}</div>
                <div style="color:#6B7280; font-size:12px;">📅 {report['frequency']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("#### 🌐 موارد إضافية")

    col3, col4 = st.columns(2)
    with col3:
        st.markdown("##### تداول")
        for key, item in TADAWUL_RESOURCES.items():
            st.markdown(f"- [{item['name']}]({item['url']}) ↗")
    with col4:
        st.markdown("##### مؤشرات اقتصادية")
        for key, item in KEY_INDICATORS_LINKS.items():
            st.markdown(f"- [{item['name']}]({item['url']}) ↗")


# ============================================
# Tab 5: Watchlist
# ============================================
with tab5:
    st.markdown("### 🎯 Watchlist مخصصة")
    info_card(
        "Watchlist",
        "أضف أي رمز من Yahoo Finance لمتابعته. مثلاً: 2222.SR لأرامكو، GLD للذهب ETF، أو NVDA لإنفيديا.",
        icon="🎯"
    )

    if "watchlist" not in st.session_state:
        st.session_state.watchlist = ["2222.SR", "1180.SR", "GLD", "TLT"]

    col_a, col_b = st.columns([3, 1])
    with col_a:
        new_symbol = st.text_input("إضافة رمز جديد", placeholder="مثلاً: 2222.SR")
    with col_b:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("➕ إضافة", use_container_width=True):
            if new_symbol and new_symbol not in st.session_state.watchlist:
                st.session_state.watchlist.append(new_symbol)
                st.rerun()

    if st.session_state.watchlist:
        rows = []
        for symbol in st.session_state.watchlist:
            df = fetch_stock_history(symbol, period)
            if not df.empty:
                rows.append({
                    "الرمز": symbol,
                    "السعر": round(df["Close"].iloc[-1], 2),
                    "تغير يومي %": round(((df["Close"].iloc[-1] / df["Close"].iloc[-2]) - 1) * 100, 2) if len(df) > 1 else 0,
                    "تغير شهري %": round(((df["Close"].iloc[-1] / df["Close"].iloc[-21]) - 1) * 100, 2) if len(df) > 21 else 0,
                    "تغير سنوي %": round(((df["Close"].iloc[-1] / df["Close"].iloc[0]) - 1) * 100, 2),
                })

        if rows:
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

        st.markdown("##### إدارة القائمة")
        to_remove = st.multiselect("حذف رموز", st.session_state.watchlist)
        if to_remove and st.button("🗑️ حذف المحدد"):
            st.session_state.watchlist = [s for s in st.session_state.watchlist if s not in to_remove]
            st.rerun()


# ============================================
# Footer
# ============================================
st.markdown("---")
st.markdown(
    "<div style='text-align:center; color:#6B7280; font-size:12px; padding:20px;'>"
    "Built for Salah Khashoggi · Macro Investment Dashboard · بيانات: Yahoo Finance | SAMA | CMA | تداول"
    "</div>",
    unsafe_allow_html=True
)
