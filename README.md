# 📊 Macro Investment Dashboard

Macro investment dashboard combining global macro + Saudi market + Divergence signals.

Built for **Salah Khashoggi** as the foundation for the macro investment engine targeting +40% in 2026.

## Features

- 🌍 Global macro (DXY, US10Y, Gold, Oil, S&P 500, Nasdaq, VIX, Bitcoin, Copper)
- 🇸🇦 Saudi market (TASI, MT30, 7 sectors with key stocks)
- ⚡ Divergence signals (6 critical macro relationships)
- 📰 Direct links to SAMA & CMA reports
- 🎯 Custom watchlist

## Files

```
app.py              # Main app
macro_data.py       # Yahoo Finance global assets
saudi_data.py       # Saudi market & sectors
divergence.py       # Divergence calculations
sama_cma.py         # Official report links
charts.py           # Plotly charts
cards.py            # UI metric cards
requirements.txt    # Python packages
```

## Run on Streamlit Cloud

1. Push to GitHub repo
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repo, select `app.py`, deploy

Live URL will be: `https://YOUR-APP.streamlit.app`
