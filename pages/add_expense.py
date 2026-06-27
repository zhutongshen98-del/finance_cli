"""添加账目页面"""

import streamlit as st
from datetime import date

from config import CATEGORIES, CATEGORY_ICONS, CATEGORY_COLORS, DB_PATH
from db import add_expense

# ---- 页面标题 ----
st.markdown("""
<div style="text-align:center; margin-bottom:10px;">
    <div style="font-size:3rem;">💰</div>
    <h2 style="margin:0;">记一笔</h2>
    <p style="color:#888;">记录每一笔收支，让消费一目了然</p>
</div>
""", unsafe_allow_html=True)

# ---- 表单卡片 ----
st.markdown('<div class="card">', unsafe_allow_html=True)

with st.form("add_form", clear_on_submit=True):
    # 金额 —— 大号数字输入
    st.markdown("#### 💵 金额")
    amount = st.number_input(
        "金额（元）", min_value=0.01, max_value=999999.99,
        step=0.01, format="%.2f", label_visibility="collapsed"
    )

    # 分类 —— 带图标的按钮式选择
    st.markdown("#### 📂 分类")
    icon_labels = [f"{CATEGORY_ICONS[c]} {c}" for c in CATEGORIES]
    category_idx = st.selectbox(
        "分类", range(len(CATEGORIES)),
        format_func=lambda i: icon_labels[i],
        label_visibility="collapsed"
    )
    category = CATEGORIES[category_idx]

    # 当前分类颜色提示
    color = CATEGORY_COLORS[category]
    st.markdown(f"""
    <div style="background:{color}22; border-left:4px solid {color};
                border-radius:8px; padding:8px 12px; margin-bottom:10px;">
        <span style="font-size:1.2rem;">{CATEGORY_ICONS[category]}</span>
        <span style="font-weight:600;color:{color};">{category}</span>
    </div>
    """, unsafe_allow_html=True)

    # 日期和备注
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### 📅 日期")
        record_date = st.date_input("日期", value=date.today(), label_visibility="collapsed")
    with col2:
        st.markdown("#### ✏️ 备注")
        note = st.text_input("备注", placeholder="选填，如：午餐外卖", label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)

    # 提交按钮
    submitted = st.form_submit_button("✅ 确认添加", use_container_width=True)

    if submitted:
        add_expense(DB_PATH, amount, category, record_date.strftime("%Y-%m-%d"), note)
        st.balloons()
        st.success(f"🎉 已添加：{CATEGORY_ICONS[category]} {amount:.2f} 元 · {category} · {record_date}")

st.markdown('</div>', unsafe_allow_html=True)
