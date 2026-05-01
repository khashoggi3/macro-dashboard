"""
رسومات Plotly التفاعلية للداشبورد
"""
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd


# ألوان الـ theme
COLORS = {
    "bg": "#0E1117",
    "card": "#1A1F2E",
    "primary": "#FFD700",   # ذهبي
    "success": "#10B981",
    "danger": "#EF4444",
    "warning": "#F59E0B",
    "text": "#E5E7EB",
    "muted": "#6B7280",
    "blue": "#3B82F6",
    "purple": "#8B5CF6",
}


def create_price_chart(df: pd.DataFrame, title: str, color: str = COLORS["primary"]) -> go.Figure:
    """رسم سعري بسيط"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["Close"],
        mode="lines",
        name=title,
        line=dict(color=color, width=2),
        fill="tozeroy",
        fillcolor=f"rgba(255, 215, 0, 0.05)",
    ))
    fig.update_layout(
        title=title,
        template="plotly_dark",
        height=300,
        margin=dict(l=10, r=10, t=40, b=10),
        showlegend=False,
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
    )
    return fig


def create_candlestick(df: pd.DataFrame, title: str) -> go.Figure:
    """شموع يابانية"""
    fig = go.Figure(data=[go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        increasing_line_color=COLORS["success"],
        decreasing_line_color=COLORS["danger"],
    )])
    fig.update_layout(
        title=title,
        template="plotly_dark",
        height=400,
        xaxis_rangeslider_visible=False,
        margin=dict(l=10, r=10, t=40, b=10),
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
    )
    return fig


def create_divergence_chart(norm_a: pd.Series, norm_b: pd.Series, name_a: str, name_b: str) -> go.Figure:
    """رسم تباعد بين أصلين (Normalized)"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=norm_a.index, y=norm_a.values,
        name=name_a,
        line=dict(color=COLORS["primary"], width=2),
    ))
    fig.add_trace(go.Scatter(
        x=norm_b.index, y=norm_b.values,
        name=name_b,
        line=dict(color=COLORS["blue"], width=2),
    ))
    fig.add_hline(y=100, line_dash="dash", line_color=COLORS["muted"], opacity=0.5)
    fig.update_layout(
        title=f"{name_a} vs {name_b} (Normalized 100)",
        template="plotly_dark",
        height=400,
        margin=dict(l=10, r=10, t=40, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
    )
    return fig


def create_correlation_chart(correlation: pd.Series, title: str) -> go.Figure:
    """رسم ارتباط متحرك"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=correlation.index,
        y=correlation.values,
        mode="lines",
        line=dict(color=COLORS["purple"], width=2),
        fill="tozeroy",
        fillcolor="rgba(139, 92, 246, 0.1)",
    ))
    fig.add_hline(y=0, line_dash="dash", line_color=COLORS["muted"])
    fig.add_hline(y=0.7, line_dash="dot", line_color=COLORS["success"], opacity=0.5)
    fig.add_hline(y=-0.7, line_dash="dot", line_color=COLORS["danger"], opacity=0.5)
    fig.update_layout(
        title=title,
        template="plotly_dark",
        height=300,
        margin=dict(l=10, r=10, t=40, b=10),
        yaxis=dict(range=[-1, 1]),
        showlegend=False,
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
    )
    return fig


def create_heatmap(macro_data: dict, period: str = "change_1m") -> go.Figure:
    """خريطة حرارية لأداء كل الأصول"""
    items = sorted(macro_data.items(), key=lambda x: x[1].get(period, 0), reverse=True)
    names = [v["name"] for k, v in items]
    values = [v.get(period, 0) for k, v in items]

    colors = [COLORS["success"] if v > 0 else COLORS["danger"] for v in values]

    fig = go.Figure(go.Bar(
        y=names, x=values, orientation="h",
        marker=dict(color=colors),
        text=[f"{v:+.2f}%" for v in values],
        textposition="outside",
    ))
    fig.update_layout(
        title=f"الأداء — {period}",
        template="plotly_dark",
        height=500,
        margin=dict(l=10, r=10, t=40, b=10),
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
        showlegend=False,
    )
    return fig


def create_relative_strength_chart(rs: pd.Series, name_a: str, name_b: str) -> go.Figure:
    """قوة نسبية بين أصلين"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=rs.index, y=rs.values,
        mode="lines",
        line=dict(color=COLORS["warning"], width=2),
    ))
    fig.update_layout(
        title=f"القوة النسبية: {name_a} / {name_b}",
        template="plotly_dark",
        height=300,
        margin=dict(l=10, r=10, t=40, b=10),
        showlegend=False,
        plot_bgcolor=COLORS["bg"],
        paper_bgcolor=COLORS["bg"],
    )
    return fig
