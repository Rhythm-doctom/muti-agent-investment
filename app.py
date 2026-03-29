"""Streamlit Web UI for Multi-Agent Investment Decision System."""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
from src.graph import run_analysis_stream

# ── Page config ───────────────────────────────────────────────────

st.set_page_config(
    page_title="AI投研团队 - 多Agent投资决策系统",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ───────────────────────────────────────────────────────

with st.sidebar:
    st.title("⚙️ 系统设置")
    st.divider()

    stock_code = st.text_input(
        "股票代码（6位）",
        value="600519",
        max_chars=6,
        placeholder="如: 600519",
        help="输入A股6位股票代码，如 600519（贵州茅台）、000858（五粮液）",
    )

    st.divider()
    st.markdown("### 📋 Agent 团队")
    st.markdown("""
| Agent | 职责 |
|-------|------|
| 🌍 宏观分析师 | 宏观经济环境 |
| 🏭 行业研究员 | 行业景气度 |
| 📊 财务分析师 | 财务报表分析 |
| 📰 舆情分析师 | 新闻与情绪 |
| ⚠️ 风控分析师 | 投资风险评估 |
| 👔 首席投资官 | 综合决策 |
""")

    st.divider()
    st.caption("🔑 请确保已配置 DEEPSEEK_API_KEY")

# ── API Key check ─────────────────────────────────────────────────

from src.config import DEEPSEEK_API_KEY

# ── Main Area ─────────────────────────────────────────────────────

st.markdown(
    "<h1 style='text-align:center'>🤖 AI投研团队</h1>"
    "<p style='text-align:center;color:gray;margin-top:-10px'>"
    "多Agent协作投资决策系统 · LangGraph + DeepSeek</p>",
    unsafe_allow_html=True,
)
st.divider()

if not DEEPSEEK_API_KEY or DEEPSEEK_API_KEY == "your_api_key_here":
    st.error(
        "⚠️ 未检测到有效的 API Key。请在 `.env` 文件或 Streamlit Cloud Secrets 中配置 `DEEPSEEK_API_KEY`。\n\n"
        "可在 [硅基流动](https://siliconflow.cn/) 或 [DeepSeek官方](https://platform.deepseek.com/) 免费获取。"
    )
    st.stop()

if len(stock_code) != 6 or not stock_code.isdigit():
    st.warning("请在左侧输入正确的6位A股股票代码。")
    st.stop()

col_l, col_c, col_r = st.columns([1, 2, 1])
with col_c:
    start_btn = st.button(
        f"🚀  开始分析  {stock_code}",
        use_container_width=True,
        type="primary",
    )

if not start_btn:
    st.info("👆 输入股票代码后点击按钮，6位AI分析师将依次展开分析。整个过程约需 2-5 分钟。")
    st.stop()

# ── Agent metadata ────────────────────────────────────────────────

AGENT_META = {
    "macro":     ("🌍", "宏观经济分析师", "macro_report"),
    "industry":  ("🏭", "行业研究员",     "industry_report"),
    "financial": ("📊", "财务分析师",     "financial_report"),
    "sentiment": ("📰", "舆情分析师",     "sentiment_report"),
    "risk":      ("⚠️", "风控分析师",     "risk_report"),
    "cio":       ("👔", "首席投资官(CIO)", "final_report"),
}
AGENT_ORDER = ["macro", "industry", "financial", "sentiment", "risk", "cio"]

# ── Streaming execution ──────────────────────────────────────────

progress = st.progress(0, text="🔄 准备启动分析...")

reports: dict[str, str] = {}
step = 0

with st.status("🔄 AI投研团队正在工作...", expanded=True) as overall_status:
    for event in run_analysis_stream(stock_code):
        for node_name, update in event.items():
            if node_name not in AGENT_META:
                continue

            icon, name, report_key = AGENT_META[node_name]
            report_content = update.get(report_key, "")
            reports[report_key] = report_content

            step += 1
            pct = step / len(AGENT_ORDER)
            progress.progress(pct, text=f"({step}/{len(AGENT_ORDER)}) {icon} {name} ✅ 完成")

            st.markdown(f"**{icon} {name}** — ✅ 完成")

    overall_status.update(label="✅ 全部分析完成！", state="complete", expanded=False)

progress.progress(1.0, text="✅ 全部分析完成！")

# ── Final Investment Memo (most prominent) ────────────────────────

st.divider()
st.markdown("## 📋 投资备忘录")

final = reports.get("final_report", "")
if final:
    st.markdown(final)
else:
    st.warning("CIO Agent 未生成最终投资备忘录。")

# ── Expandable Individual Reports ─────────────────────────────────

st.divider()
st.markdown("## 📂 各分析师详细报告")

for key in ["macro", "industry", "financial", "sentiment", "risk"]:
    icon, name, report_key = AGENT_META[key]
    content = reports.get(report_key, "（未生成）")
    with st.expander(f"{icon} {name} 完整报告", expanded=False):
        st.markdown(content)
