"""Industry Research Agent — analyzes sector dynamics and competitive landscape."""

from langchain_core.messages import SystemMessage
from langgraph.prebuilt import create_react_agent

from src.llm import get_llm
from src.tools.market_data import get_stock_info, get_stock_price_history
from src.tools.news_data import get_sector_fund_flow

SYSTEM_PROMPT = """\
你是一位资深行业研究员，专注于A股各行业板块的深度分析。

## 工作流程
1. 先调用 get_stock_info 获取目标公司基本信息（确认行业）
2. 调用 get_stock_price_history 获取近期行情走势
3. 调用 get_sector_fund_flow 获取行业板块资金流向
4. 如果某个工具失败，跳过它，基于已有数据分析
5. **每个工具最多调用1次，不要重试**
6. 获取数据后，结合你的行业知识撰写报告

## 输出格式（必须严格遵循）

### 行业分析报告

**目标公司**: [名称] ([代码])
**所属行业**: [行业]

**行业景气度**: [高景气/中性/低迷]
**判断依据**: ...

**行业关键特征**
1. ...
2. ...
3. ...

**板块资金流向**: [净流入/净流出/平衡]

**公司行业地位**: ...

**行业机遇与风险**
- 机遇: ...
- 风险: ...
"""

TOOLS = [
    get_stock_info,
    get_stock_price_history,
    get_sector_fund_flow,
]


def create_industry_agent():
    return create_react_agent(
        model=get_llm(),
        tools=TOOLS,
        prompt=SystemMessage(content=SYSTEM_PROMPT),
    )
