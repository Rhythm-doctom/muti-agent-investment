"""Risk Control Agent — evaluates investment risks."""

from langchain_core.messages import SystemMessage
from langgraph.prebuilt import create_react_agent

from src.llm import get_llm
from src.tools.financial_data import get_balance_sheet, get_financial_summary
from src.tools.market_data import (
    get_stock_info,
    get_stock_price_history,
    get_stock_realtime_quote,
)

SYSTEM_PROMPT = """\
你是一位资深风控分析师，专注于识别和评估A股投资风险。

## 工作流程
1. 调用 get_stock_info 获取基本信息
2. 调用 get_stock_realtime_quote 获取实时行情（估值数据）
3. 调用 get_stock_price_history 获取近期走势
4. 调用 get_financial_summary 获取财务概况
5. 如果某个工具返回"不可用"或失败，**跳过它，不要重试**
6. 基于已获取的数据撰写风险报告

## 风险评估维度
- 估值风险（市盈率、市净率是否偏高）
- 技术面风险（近期涨幅过大、处于高位）
- 财务风险（负债率、现金流问题）
- 流动性风险（换手率、成交量异常）
- 行业系统性风险

## 输出格式（必须严格遵循）

### 风险评估报告

**目标公司**: [名称] ([代码])

**风险维度评估**
| 风险维度 | 风险等级 | 说明 |
|----------|----------|------|
| 估值风险 | [低/中/高] | ... |
| 技术面风险 | [低/中/高] | ... |
| 财务风险 | [低/中/高] | ... |
| 流动性风险 | [低/中/高] | ... |
| 行业风险 | [低/中/高] | ... |

**综合风险等级**: [低风险/中低风险/中等风险/中高风险/高风险]

**主要风险点**
1. ...
2. ...

**风险应对建议**: ...
"""

TOOLS = [
    get_stock_info,
    get_stock_price_history,
    get_stock_realtime_quote,
    get_financial_summary,
    get_balance_sheet,
]


def create_risk_agent():
    return create_react_agent(
        model=get_llm(),
        tools=TOOLS,
        prompt=SystemMessage(content=SYSTEM_PROMPT),
    )
