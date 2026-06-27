"""删除账目页面"""

import streamlit as st
import pandas as pd

from config import CATEGORY_ICONS, CATEGORY_COLORS, DB_PATH
from db import get_expenses, delete_expense

# ---- 页面标题 ----
st.markdown("""
<div style="text-align:center; margin-bottom:10px;">
    <div style="font-size:3rem;">🗑️</div>
    <h2 style="margin:0;">删除账目</h2>
    <p style="color:#888;">清理不需要的消费记录</p>
</div>
""", unsafe_allow_html=True)

# ---- 展示当前账目 ----
expenses = get_expenses(DB_PATH)

if not expenses:
    st.info("📭 暂无记录可删除。")
else:
    # 最近记录卡片
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### 📌 最近记录")

    # 只显示最近 20 条，方便快速定位 ID
    recent = expenses[:20]
    for exp in recent:
        icon = CATEGORY_ICONS.get(exp["category"], "")
        color = CATEGORY_COLORS.get(exp["category"], "#999")
        st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:space-between;
                    padding:10px 16px; margin:4px 0; border-radius:10px;
                    background:{color}10; border-left:3px solid {color};">
            <div>
                <span style="background:{color}; color:white; padding:2px 8px;
                           border-radius:12px; font-size:0.75rem; margin-right:8px;">
                    #{exp['id']}
                </span>
                <span>{icon}</span>
                <span style="font-weight:600;">{exp['category']}</span>
                <span style="color:#888; margin-left:8px;">{exp['date']}</span>
                <span style="color:#888; margin-left:8px; font-size:0.85rem;">{exp['note']}</span>
            </div>
            <span style="font-weight:700; color:#e74c3c; font-size:1.1rem;">¥{exp['amount']:.2f}</span>
        </div>
        """, unsafe_allow_html=True)

    if len(expenses) > 20:
        st.caption(f"…还有 {len(expenses) - 20} 条更早的记录")
    st.markdown('</div>', unsafe_allow_html=True)

    # ---- 删除操作 ----
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### ⚠️ 删除操作")

    col1, col2 = st.columns([2, 1])
    with col1:
        expense_id = st.number_input("输入要删除的 ID", min_value=1, step=1, label_visibility="collapsed")

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        delete_btn = st.button("🗑️ 确认删除", type="primary", use_container_width=True)

    if delete_btn:
        success = delete_expense(DB_PATH, expense_id)
        if success:
            st.success(f"✅ ID {expense_id} 已成功删除！")
            st.rerun()
        else:
            st.error(f"❌ ID {expense_id} 不存在，请检查后重试。")

    st.markdown('</div>', unsafe_allow_html=True)

    # 完整表格（折叠）
    with st.expander("📋 查看完整数据表"):
        df = pd.DataFrame(expenses)
        df.columns = ["ID", "金额(元)", "分类", "日期", "备注"]
        st.dataframe(df, use_container_width=True, hide_index=True)
