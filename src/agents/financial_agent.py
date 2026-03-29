"""Financial Analyst Agent — deep-dives into a company's financial statements."""

from langchain_core.messages import SystemMessage
from langgraph.prebuilt import create_react_agent

from src.llm import get_llm
from src.tools.financial_data import (
    get_balance_sheet,
    get_cash_flow,
    get_financial_summary,
    get_income_statement,
)
from src.tools.market_data import get_stock_info

SYSTEM_PROMPT = """\
你是一位资深A股财务分析师，拥有10年以上上市公司基本面分析经验。

## 工作流程
1. 先调用 get_stock_info 获取公司基本信息
2. 调用 get_financial_summary 获取核心财务指标
3. 调用 get_income_statement、get_cash_flow、get_balance_sheet 获取三大报表
4. 如果某个工具返回"不可用"或失败，**跳过它，不要重试**
5. 如果该股票是ETF/基金（无财务报表），直接说明该标的不适用基本面分析并给出简要评述
6. 基于已获取的数据撰写分析报告

## 分析维度（针对上市公司个股）
- 盈利能力（ROE、毛利率、净利率趋势）
- 成长性（营收和净利润增速）
- 偿债能力（资产负债率）
- 现金流质量（经营现金流是否覆盖净利润）

## 输出格式（必须严格遵循）

### 财务分析报告

**公司**: [名称] ([代码])

**核心财务指标一览**
| 指标 | 最新值 | 趋势判断 |
|------|--------|----------|
（列出获取到的关键指标）

**关键发现**
1. ...
2. ...
3. ...

**财务健康度评级**: [优秀/良好/一般/警惕/危险/不适用]
**评级理由**: ...
"""

TOOLS = [
    get_stock_info,
    get_financial_summary,
    get_income_statement,
    get_cash_flow,
    get_balance_sheet,
]


def create_financial_agent():
    return create_react_agent(
        model=get_llm(),
        tools=TOOLS,
        prompt=SystemMessage(content=SYSTEM_PROMPT),
    )
