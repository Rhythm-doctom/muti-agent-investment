"""Financial statement data tools powered by AkShare."""

import akshare as ak
from langchain_core.tools import tool


@tool
def get_financial_summary(code: str) -> str:
    """获取A股个股最近几期的核心财务指标：营收、净利润、ROE、毛利率、净利率、每股收益等。
    code为6位股票代码，如'600519'。注意：ETF基金代码无法获取财务数据。"""
    try:
        df = ak.stock_financial_abstract_ths(symbol=code, indicator="按报告期")
        if df is None or df.empty:
            return f"股票 {code} 无财务摘要数据（可能是ETF/基金/指数，非个股）"
        df = df.head(8)
        return f"股票 {code} 最近财务摘要:\n{df.to_string(index=False)}"
    except Exception as e:
        return f"股票 {code} 财务摘要不可用（可能是ETF/基金/指数，非上市公司个股）: {e}"


@tool
def get_income_statement(code: str) -> str:
    """获取A股个股利润表关键数据（营业收入、营业成本、净利润等）。
    code为6位股票代码。注意：ETF基金代码无法获取财务数据。"""
    try:
        df = ak.stock_financial_report_sina(stock=code, symbol="利润表")
        if df is None or df.empty:
            return f"股票 {code} 无利润表数据（可能是ETF/基金/指数）"
        df = df.head(6)
        key_cols = [c for c in df.columns if any(k in c for k in ["报告日", "营业收入", "营业成本", "净利润", "利润总额"])]
        if key_cols:
            return f"股票 {code} 利润表（关键指标）:\n{df[key_cols].to_string(index=False)}"
        return f"股票 {code} 利润表:\n{df.iloc[:, :15].to_string(index=False)}"
    except Exception as e:
        return f"股票 {code} 利润表不可用（可能是ETF/基金/指数）: {e}"


@tool
def get_cash_flow(code: str) -> str:
    """获取A股个股现金流量表关键数据（经营/投资/筹资活动现金流）。
    code为6位股票代码。注意：ETF基金代码无法获取财务数据。"""
    try:
        df = ak.stock_financial_report_sina(stock=code, symbol="现金流量表")
        if df is None or df.empty:
            return f"股票 {code} 无现金流量表数据（可能是ETF/基金/指数）"
        df = df.head(6)
        key_cols = [c for c in df.columns if any(k in c for k in ["报告日", "经营活动", "投资活动", "筹资活动", "现金"])]
        if key_cols:
            return f"股票 {code} 现金流量表（关键指标）:\n{df[key_cols].to_string(index=False)}"
        return f"股票 {code} 现金流量表:\n{df.iloc[:, :10].to_string(index=False)}"
    except Exception as e:
        return f"股票 {code} 现金流量表不可用（可能是ETF/基金/指数）: {e}"


@tool
def get_balance_sheet(code: str) -> str:
    """获取A股个股资产负债表关键数据（总资产、总负债、净资产等）。
    code为6位股票代码。注意：ETF基金代码无法获取财务数据。"""
    try:
        df = ak.stock_financial_report_sina(stock=code, symbol="资产负债表")
        if df is None or df.empty:
            return f"股票 {code} 无资产负债表数据（可能是ETF/基金/指数）"
        df = df.head(6)
        key_cols = [c for c in df.columns if any(k in c for k in ["报告日", "总资产", "总负债", "净资产", "资产合计", "负债合计"])]
        if key_cols:
            return f"股票 {code} 资产负债表（关键指标）:\n{df[key_cols].to_string(index=False)}"
        return f"股票 {code} 资产负债表:\n{df.iloc[:, :10].to_string(index=False)}"
    except Exception as e:
        return f"股票 {code} 资产负债表不可用（可能是ETF/基金/指数）: {e}"
