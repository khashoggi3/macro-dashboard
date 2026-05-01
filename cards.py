"""
بطاقات مؤشرات للداشبورد
"""
import streamlit as st


def metric_card(label: str, value, change: float, suffix: str = "%"):
    """بطاقة مؤشر مع تغير"""
    delta_color = "normal"
    arrow = "↑" if change > 0 else ("↓" if change < 0 else "→")
    color = "#10B981" if change > 0 else ("#EF4444" if change < 0 else "#6B7280")

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #1A1F2E 0%, #2A2F3E 100%);
        border: 1px solid #2A2F3E;
        border-radius: 12px;
        padding: 16px;
        text-align: right;
        direction: rtl;
    ">
        <div style="color: #6B7280; font-size: 13px; margin-bottom: 8px;">{label}</div>
        <div style="color: #E5E7EB; font-size: 28px; font-weight: 700; margin-bottom: 4px;">
            {value if isinstance(value, str) else f"{value:,.2f}"}
        </div>
        <div style="color: {color}; font-size: 14px; font-weight: 600;">
            {arrow} {abs(change):.2f}{suffix}
        </div>
    </div>
    """, unsafe_allow_html=True)


def signal_card(name: str, signal_strength: str, divergence: float, correlation: float, description: str):
    """بطاقة إشارة Divergence"""
    strength_color = {
        "قوية": "#EF4444",
        "متوسطة": "#F59E0B",
        "ضعيفة": "#10B981",
    }.get(signal_strength, "#6B7280")

    st.markdown(f"""
    <div style="
        background: #1A1F2E;
        border: 1px solid #2A2F3E;
        border-right: 4px solid {strength_color};
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 12px;
        direction: rtl;
        text-align: right;
    ">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <span style="background: {strength_color}20; color: {strength_color};
                  padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;">
                إشارة {signal_strength}
            </span>
            <h4 style="color: #E5E7EB; margin: 0; font-size: 16px;">{name}</h4>
        </div>
        <div style="color: #9CA3AF; font-size: 13px; margin-bottom: 12px;">{description}</div>
        <div style="display: flex; gap: 24px; font-size: 13px;">
            <div>
                <span style="color: #6B7280;">قوة التباعد: </span>
                <span style="color: #FFD700; font-weight: 600;">{divergence:.2f}%</span>
            </div>
            <div>
                <span style="color: #6B7280;">الارتباط: </span>
                <span style="color: #3B82F6; font-weight: 600;">{correlation:.2f}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def info_card(title: str, content: str, icon: str = "ℹ️"):
    """بطاقة معلوماتية"""
    st.markdown(f"""
    <div style="
        background: #1A1F2E;
        border: 1px solid #2A2F3E;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 12px;
        direction: rtl;
        text-align: right;
    ">
        <div style="color: #FFD700; font-size: 14px; font-weight: 600; margin-bottom: 8px;">
            {icon} {title}
        </div>
        <div style="color: #E5E7EB; font-size: 14px; line-height: 1.6;">
            {content}
        </div>
    </div>
    """, unsafe_allow_html=True)
