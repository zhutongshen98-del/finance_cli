"""查看列表页面"""

import streamlit as st
import pandas as pd

from config import CATEGORIES, CATEGORY_ICONS, CATEGORY_COLORS, DB_PATH
from db import get_expenses

# ---- 页面标题 ----
st.markdown("""
<div style="text-align:center; margin-bottom:10px;">
    <div style="font-size:3rem;">📋</div>
    <h2 style="margin:0;">账单明细</h2>
    <p style="color:#888;">筛选查看每一笔消费记录</p>
</div>
""", unsafe_allow_html=True)

# ---- 顶部统计卡片 ----
all_data = get_expenses(DB_PATH)
total_amount = sum(e["amount"] for e in all_data)
total_count = len(all_data)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
    <div class="stat-card">
        <div class="icon">💳</div>
        <div class="value">{total_count}</div>
        <div class="label">总笔数</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="stat-card">
        <div class="icon">💰</div>
        <div class="value">¥{total_amount:,.2f}</div>
        <div class="label">总支出</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    avg = total_amount / total_count if total_count > 0 else 0
    st.markdown(f"""
    <div class="stat-card">
        <div class="icon">📊</div>
        <div class="value">¥{avg:,.2f}</div>
        <div class="label">笔均金额</div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    # 本月
    from datetime import date
    this_month = date.today().strftime("%Y-%m")
    month_data = get_expenses(DB_PATH, month=this_month)
    month_total = sum(e["amount"] for e in month_data)
    st.markdown(f"""
    <div class="stat-card">
        <div class="icon">📅</div>
        <div class="value">¥{month_total:,.2f}</div>
        <div class="label">本月支出</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---- 筛选条件 ----
st.markdown('<div class="card">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    months = sorted({row["date"][:7] for row in all_data}, reverse=True)
    month_options = ["📅 全部月份"] + months
    selected_month = st.selectbox("按月份筛选", month_options, label_visibility="collapsed")
with col2:
    category_options = ["📂 全部分类"] + CATEGORIES
    selected_category = st.selectbox("按分类筛选", category_options, label_visibility="collapsed")
with col3:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 重置筛选", use_container_width=True):
        st.rerun()
st.markdown('</div>', unsafe_allow_html=True)

# ---- 查询 ----
month_filter = None if selected_month.startswith("📅") else selected_month
cat_filter = None if selected_category.startswith("📂") else selected_category
expenses = get_expenses(DB_PATH, month=month_filter, category=cat_filter)

# ---- 展示 ----
if not expenses:
    st.info("📭 暂无记录，去「添加账目」记一笔吧！")
else:
    df = pd.DataFrame(expenses)
    df.columns = ["ID", "金额(元)", "分类", "日期", "备注"]

    # 给金额加颜色（支出为红色调）
    def color_amount(val):
        return f'color: #e74c3c; font-weight: 600;'

    # 给分类加标签
    def format_category(cat):
        icon = CATEGORY_ICONS.get(cat, "")
        return f"{icon} {cat}"

    df_display = df.copy()
    df_display["分类"] = df_display["分类"].apply(format_category)
    df_display = df_display.rename(columns={
        "ID": "🔢 ID", "金额(元)": "💵 金额",
        "分类": "📂 分类", "日期": "📅 日期", "备注": "📝 备注"
    })

    st.dataframe(
        df_display,
        use_container_width=True,
        hide_index=True,
        column_config={
            "💵 金额": st.column_config.NumberColumn(format="¥%.2f"),
        }
    )

    # 底部汇总条
    filtered_total = sum(e["amount"] for e in expenses)
    st.markdown(f"""
    <div style="background:white; border-radius:12px; padding:12px 20px; margin-top:10px;
                box-shadow:0 2px 12px rgba(0,0,0,0.06); display:flex; justify-content:space-between;">
        <span style="color:#888;">筛选结果</span>
        <span><strong>{len(expenses)}</strong> 笔 · 合计 <strong style="color:#e74c3c;">¥{filtered_total:,.2f}</strong></span>
    </div>
    """, unsafe_allow_html=True)
