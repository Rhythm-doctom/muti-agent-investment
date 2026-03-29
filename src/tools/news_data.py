"""Financial news and sentiment data tools powered by AkShare."""

import akshare as ak
from langchain_core.tools import tool


@tool
def get_stock_news(code: str) -> str:
    """获取A股个股最新相关新闻资讯（来自东方财富）。code为6位股票代码，如 '600519'。"""
    try:
        df = ak.stock_news_em(symbol=code)
        if df is None or df.empty:
            return f"未获取到股票 {code} 的新闻数据"
        df = df.head(15)
        lines = []
        for _, row in df.iterrows():
            title = row.get("新闻标题", "")
            content = row.get("新闻内容", "")
            pub_time = row.get("发布时间", "")
            source = row.get("文章来源", "")
            snippet = content[:150] + "..." if len(str(content)) > 150 else content
            lines.append(f"[{pub_time}] {title} ({source})\n  {snippet}")
        return f"股票 {code} 最新新闻:\n\n" + "\n\n".join(lines)
    except Exception as e:
        return f"获取股票 {code} 新闻失败: {e}"


@tool
def get_market_sentiment() -> str:
    """获取A股市场整体情绪指标：涨跌家数统计，反映当前市场多空情绪。"""
    try:
        df = ak.stock_market_activity_legu()
        if df is None or df.empty:
            return "未获取到市场情绪数据"
        df = df.tail(10)
        return f"A股市场活跃度（最近10天）:\n{df.to_string(index=False)}"
    except Exception as e:
        return f"获取市场情绪数据失败: {e}"


@tool
def get_sector_fund_flow(sector: str) -> str:
    """获取A股行业板块资金流向数据，判断资金偏好。sector参数为行业名称，如 '白酒'、'新能源'、'半导体'。"""
    try:
        df = ak.stock_sector_fund_flow_rank(indicator="今日", sector_type="行业资金流")
        if df is None or df.empty:
            return "未获取到板块资金流向数据"
        matched = df[df["名称"].str.contains(sector, na=False)]
        if not matched.empty:
            return f"'{sector}' 板块资金流向:\n{matched.to_string(index=False)}"
        return f"行业板块资金流向排名:\n{df.head(20).to_string(index=False)}"
    except Exception as e:
        return f"获取板块资金流向失败: {e}"
