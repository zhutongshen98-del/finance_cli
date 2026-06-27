"""分类统计页面"""

import streamlit as st
import pandas as pd

from config import CATEGORIES, CATEGORY_ICONS, CATEGORY_COLORS, DB_PATH
from db import get_expenses

# ---- 页面标题 ----
st.markdown("""
<div style="text-align:center; margin-bottom:10px;">
    <div style="font-size:3rem;">📊</div>
    <h2 style="margin:0;">分类统计</h2>
    <p style="color:#888;">一目了然，钱都花在哪儿了</p>
</div>
""", unsafe_allow_html=True)

# ---- 数据准备 ----
all_data = get_expenses(DB_PATH)
months = sorted({row["date"][:7] for row in all_data}, reverse=True)

if not all_data:
    st.info("📭 暂无数据，先去添加几笔账目吧！")
else:
    # 月份筛选
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        month_options = ["📅 全部"] + months
        selected_month = st.selectbox("", month_options, label_visibility="collapsed")

    month_filter = None if selected_month == "📅 全部" else selected_month
    expenses = get_expenses(DB_PATH, month=month_filter)
    df = pd.DataFrame(expenses)

    # ---- 顶部概览卡片 ----
    total = df["amount"].sum()
    count = len(df)
    max_cat = df.groupby("category")["amount"].sum().idxmax() if not df.empty else "-"
    max_cat_icon = CATEGORY_ICONS.get(max_cat, "")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="icon">💰</div>
            <div class="value">¥{total:,.2f}</div>
            <div class="label">总支出</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="icon">📝</div>
            <div class="value">{count}</div>
            <div class="label">总笔数</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        daily = total / 30 if month_filter else total / max(len(months) * 30, 1)
        st.markdown(f"""
        <div class="stat-card">
            <div class="icon">📅</div>
            <div class="value">¥{daily:,.0f}</div>
            <div class="label">日均支出</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="stat-card">
            <div class="icon">{max_cat_icon}</div>
            <div class="value">{max_cat}</div>
            <div class="label">最多分类</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ---- 按分类聚合 ----
    stats = df.groupby("category").agg(
        笔数=("id", "count"),
        合计金额=("amount", "sum")
    ).reset_index()
    stats["合计金额"] = stats["合计金额"].round(2)
    stats["占比"] = (stats["合计金额"] / total * 100).round(1)
    stats = stats.sort_values("合计金额", ascending=False)

    # ---- 柱状图 + 排名 ----
    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 📊 支出柱状图")

        chart_data = stats.set_index("category")[["合计金额"]]
        # 按完整分类列表补全缺失项
        full_index = pd.Index(CATEGORIES, name="category")
        chart_data = chart_data.reindex(full_index, fill_value=0)

        st.bar_chart(
            chart_data,
            use_container_width=True,
            color=[CATEGORY_COLORS.get(c, "#999") for c in chart_data.index],
            height=350,
        )
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 🏆 支出排名")

        for _, row in stats.iterrows():
            cat = row["category"]
            icon = CATEGORY_ICONS.get(cat, "")
            color = CATEGORY_COLORS.get(cat, "#999")
            pct = row["占比"]
            amt = row["合计金额"]
            cnt = int(row["笔数"])

            st.markdown(f"""
            <div style="margin-bottom:14px;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span>{icon} <strong>{cat}</strong></span>
                    <span style="font-weight:700;">¥{amt:,.2f}</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:0.8rem; color:#888;">
                    <span>{cnt} 笔</span>
                    <span>{pct}%</span>
                </div>
                <div class="progress-bar-wrap">
                    <div class="progress-bar-fill" style="width:{pct}%; background:{color};"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # ---- 统计表 ----
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### 📋 详细统计表")

    # 补全所有分类（即使金额为 0）
    all_stats = pd.DataFrame({"category": CATEGORIES})
    all_stats = all_stats.merge(stats, on="category", how="left").fillna(0)
    all_stats["笔数"] = all_stats["笔数"].astype(int)
    all_stats["合计金额"] = all_stats["合计金额"].round(2)
    all_stats["占比"] = all_stats["占比"].round(1).astype(str) + "%"

    display_stats = all_stats.copy()
    display_stats["分类"] = display_stats["category"].apply(
        lambda c: f"{CATEGORY_ICONS.get(c, '')} {c}"
    )
    display_stats = display_stats[["分类", "笔数", "合计金额", "占比"]]

    st.dataframe(
        display_stats,
        use_container_width=True,
        hide_index=True,
        column_config={
            "合计金额": st.column_config.NumberColumn("合计金额", format="¥%.2f"),
        }
    )

    total_row = pd.DataFrame([{
        "分类": "🔵 **合计**",
        "笔数": int(all_stats["笔数"].sum()),
        "合计金额": f"¥{total:,.2f}",
        "占比": "100%",
    }])
    st.dataframe(total_row, use_container_width=True, hide_index=True)

    st.markdown('</div>', unsafe_allow_html=True)
