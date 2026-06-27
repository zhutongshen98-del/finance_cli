"""记账工具 — 主入口"""

import streamlit as st

from config import DB_PATH
from db import init_db, get_expenses

# ---- 页面配置 ----
st.set_page_config(page_title="记账工具", page_icon="💰", layout="wide")

# ---- 全局样式 ----
st.markdown("""
<style>
    /* 整体背景 */
    .stApp { background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); }

    /* 卡片容器 */
    .card {
        background: white;
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        margin-bottom: 16px;
    }

    /* 数字大屏 */
    .big-number {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .big-number-small {
        font-size: 1.5rem;
        font-weight: 700;
        color: #333;
    }

    /* 分类标签 */
    .category-tag {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        color: white;
    }

    /* 统计卡片 */
    .stat-card {
        background: white;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    }
    .stat-card .icon { font-size: 2rem; }
    .stat-card .value { font-size: 1.8rem; font-weight: 700; color: #333; }
    .stat-card .label { font-size: 0.85rem; color: #888; margin-top: 4px; }

    /* 进度条样式 */
    .progress-bar-wrap {
        background: #eee;
        border-radius: 10px;
        height: 20px;
        margin: 4px 0;
        overflow: hidden;
    }
    .progress-bar-fill {
        height: 100%;
        border-radius: 10px;
        transition: width 0.5s ease;
    }

    /* 按钮增强 */
    .stButton > button {
        border-radius: 10px !important;
        font-weight: 600 !important;
        transition: all 0.2s !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }

    /* 表单输入框 */
    div[data-baseweb="input"] input,
    div[data-baseweb="select"] {
        border-radius: 10px !important;
    }

    /* 侧边栏 */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%) !important;
    }
    section[data-testid="stSidebar"] * {
        color: #e0e0e0 !important;
    }
    section[data-testid="stSidebar"] h2 {
        color: white !important;
        font-weight: 700 !important;
    }
    section[data-testid="stSidebar"] [data-testid="stMarkdown"] p {
        color: #aaa !important;
    }
</style>
""", unsafe_allow_html=True)

# ---- 初始化数据库 ----
init_db(DB_PATH)

# ---- 侧边栏信息 ----
with st.sidebar:
    st.markdown("## 💰 记账工具")
    st.markdown("*每一笔，都算数*")

    # 汇总数据
    all_expenses = get_expenses(DB_PATH)
    total_amount = sum(e["amount"] for e in all_expenses)
    total_count = len(all_expenses)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("总支出", f"¥{total_amount:,.2f}")
    with col2:
        st.metric("总笔数", f"{total_count}")

    if all_expenses:
        # 本月统计
        from datetime import date
        this_month = date.today().strftime("%Y-%m")
        month_expenses = get_expenses(DB_PATH, month=this_month)
        month_total = sum(e["amount"] for e in month_expenses)
        st.metric(f"本月（{this_month}）", f"¥{month_total:,.2f}")

    st.markdown("---")

# ---- 导航 ----
pages = [
    st.Page("pages/add_expense.py", title="📝 添加账目"),
    st.Page("pages/view_list.py", title="📋 查看列表"),
    st.Page("pages/delete_expense.py", title="🗑️ 删除账目"),
    st.Page("pages/statistics.py", title="📊 分类统计"),
]

pg = st.navigation({"功能导航": pages})
pg.run()
