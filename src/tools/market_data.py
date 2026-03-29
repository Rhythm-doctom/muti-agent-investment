"""A-share market data tools powered by AkShare."""

import akshare as ak
import pandas as pd
from langchain_core.tools import tool


@tool
def get_stock_info(code: str) -> str:
    """获取A股个股基本信息（名称、行业、市值、市盈率等）。code为6位股票代码，如 '600519'。"""
    try:
        df = ak.stock_individual_info_em(symbol=code)
        pairs = dict(zip(df["item"], df["value"]))
        lines = [f"{k}: {v}" for k, v in pairs.items()]
        return "\n".join(lines)
    except Exception as e:
        return f"获取股票 {code} 基本信息失败: {e}"


@tool
def get_stock_price_history(code: str, days: int = 60) -> str:
    """获取A股个股近N个交易日的日K线数据。返回日期、开盘价、收盘价、最高价、最低价、成交量。code为6位股票代码。"""
    try:
        df = ak.stock_zh_a_hist(
            symbol=code, period="daily", adjust="qfq"
        )
        df = df.tail(days)
        cols = ["日期", "开盘", "收盘", "最高", "最低", "成交量", "涨跌幅"]
        available = [c for c in cols if c in df.columns]
        result = df[available].to_string(index=False)
        latest = df.iloc[-1]
        first = df.iloc[0]
        change_pct = (latest["收盘"] - first["收盘"]) / first["收盘"] * 100
        summary = (
            f"\n\n--- 摘要 ---\n"
            f"区间: {first['日期']} ~ {latest['日期']} (共{len(df)}个交易日)\n"
            f"区间涨跌幅: {change_pct:.2f}%\n"
            f"最新收盘价: {latest['收盘']}"
        )
        return result + summary
    except Exception as e:
        return f"获取股票 {code} 历史行情失败: {e}"


@tool
def get_stock_realtime_quote(code: str) -> str:
    """获取A股个股最新实时行情快照，包含最新价、涨跌幅、成交额、换手率等。code为6位股票代码。"""
    try:
        df = ak.stock_zh_a_spot_em()
        row = df[df["代码"] == code]
        if row.empty:
            return f"未找到股票代码 {code} 的实时行情"
        row = row.iloc[0]
        fields = {
            "名称": row.get("名称"),
            "最新价": row.get("最新价"),
            "涨跌幅(%)": row.get("涨跌幅"),
            "涨跌额": row.get("涨跌额"),
            "成交量(手)": row.get("成交量"),
            "成交额": row.get("成交额"),
            "换手率(%)": row.get("换手率"),
            "市盈率": row.get("市盈率-动态"),
            "市净率": row.get("市净率"),
            "总市值": row.get("总市值"),
            "流通市值": row.get("流通市值"),
            "52周最高": row.get("52周最高"),
            "52周最低": row.get("52周最低"),
        }
        return "\n".join(f"{k}: {v}" for k, v in fields.items() if v is not None)
    except Exception as e:
        return f"获取股票 {code} 实时行情失败: {e}"
