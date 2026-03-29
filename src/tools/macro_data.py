"""Macro-economic data tools powered by AkShare."""

import akshare as ak
from langchain_core.tools import tool


@tool
def get_gdp_data() -> str:
    """获取中国GDP季度数据（最近8个季度），包含GDP绝对值和同比增速。"""
    try:
        df = ak.macro_china_gdp()
        if df is None or df.empty:
            return "未获取到GDP数据"
        df = df.tail(8)
        return f"中国GDP数据（最近8个季度）:\n{df.to_string(index=False)}"
    except Exception as e:
        return f"获取GDP数据失败: {e}"


@tool
def get_cpi_data() -> str:
    """获取中国CPI（居民消费价格指数）月度数据，反映通胀水平。"""
    try:
        df = ak.macro_china_cpi_monthly()
        if df is None or df.empty:
            return "未获取到CPI数据"
        df = df.tail(12)
        return f"中国CPI月度数据（最近12个月）:\n{df.to_string(index=False)}"
    except Exception as e:
        return f"获取CPI数据失败: {e}"


@tool
def get_pmi_data() -> str:
    """获取中国PMI（采购经理指数）月度数据。PMI>50表示经济扩张，<50表示收缩。"""
    try:
        df = ak.macro_china_pmi()
        if df is None or df.empty:
            return "未获取到PMI数据"
        df = df.tail(12)
        return f"中国PMI月度数据（最近12个月）:\n{df.to_string(index=False)}"
    except Exception as e:
        return f"获取PMI数据失败: {e}"


@tool
def get_money_supply() -> str:
    """获取中国货币供应量（M0/M1/M2）数据，反映市场流动性状况。"""
    try:
        df = ak.macro_china_money_supply()
        if df is None or df.empty:
            return "未获取到货币供应量数据"
        df = df.tail(12)
        return f"中国货币供应量数据（最近12个月）:\n{df.to_string(index=False)}"
    except Exception as e:
        return f"获取货币供应量数据失败: {e}"


@tool
def get_shibor_data() -> str:
    """获取SHIBOR（上海银行间同业拆放利率）数据，反映资金面松紧。包含隔夜、1周、1月、3月等期限利率。"""
    try:
        df = ak.macro_china_shibor_all()
        if df is None or df.empty:
            return "未获取到SHIBOR数据"
        df = df.tail(20)
        return f"SHIBOR利率数据（最近20天）:\n{df.to_string(index=False)}"
    except Exception as e:
        return f"获取SHIBOR数据失败: {e}"
