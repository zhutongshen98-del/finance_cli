# 记账工具 (Finance CLI)

一个基于 Python + Streamlit + SQLite3 的个人记账 Web 应用。

## 项目结构

```
finance_cli/
├── app.py               # 主入口，侧边栏导航
├── config.py            # 全局配置（分类列表、数据库路径）
├── db.py                # 数据库操作层（增删查）
├── pages/               # Streamlit 页面模块
│   ├── add_expense.py   # 添加账目
│   ├── view_list.py     # 查看列表 + 筛选
│   ├── delete_expense.py # 删除账目
│   └── statistics.py    # 分类统计（柱状图 + 表格）
├── requirements.txt     # Python 依赖
└── finance.db           # SQLite 数据库（自动生成）
```

## 技术栈

- **Web 框架**: Streamlit
- **数据库**: SQLite3（Python 标准库）
- **数据处理**: pandas
- **语言**: Python 3.12+

## 启动方式

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 功能说明

1. **添加账目** — 填写金额、分类、日期、备注，提交保存
2. **查看列表** — 按月份和分类筛选，表格展示所有记录
3. **删除账目** — 输入 ID 确认删除
4. **分类统计** — 按分类汇总金额，柱状图 + 统计表

## 数据库

- 表名: `expenses`
- 字段: `id` (自增主键), `amount` (金额), `category` (分类), `date` (日期), `note` (备注)
- 预设分类: 餐饮、交通、购物、娱乐、居住、其他

## 编码约定

- 所有 UI 文本使用中文
- 数据库操作函数统一接收 `db_path` 参数
- 配置文件集中管理常量和预设值
