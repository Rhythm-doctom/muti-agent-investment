"""Quick smoke tests for data tools — run with: python -m tests.test_tools"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def test_stock_info():
    from src.tools.market_data import get_stock_info
    result = get_stock_info.invoke({"code": "600519"})
    print("=== Stock Info ===")
    print(result[:500])
    assert "600519" in result or "茅台" in result or "失败" not in result


def test_financial_summary():
    from src.tools.financial_data import get_financial_summary
    result = get_financial_summary.invoke({"code": "600519"})
    print("\n=== Financial Summary ===")
    print(result[:500])


def test_gdp():
    from src.tools.macro_data import get_gdp_data
    result = get_gdp_data.invoke({})
    print("\n=== GDP Data ===")
    print(result[:500])


def test_stock_news():
    from src.tools.news_data import get_stock_news
    result = get_stock_news.invoke({"code": "600519"})
    print("\n=== Stock News ===")
    print(result[:500])


if __name__ == "__main__":
    test_stock_info()
    test_financial_summary()
    test_gdp()
    test_stock_news()
    print("\nAll tool smoke tests passed!")
