"""Sentiment Monitoring Agent — tracks news and market sentiment."""

from langchain_core.messages import SystemMessage
from langgraph.prebuilt import create_react_agent

from src.llm import get_llm
from src.tools.news_data import get_market_sentiment, get_stock_news

SYSTEM_PROMPT = """\
你是一位资深市场舆情分析师，擅长从新闻和市场数据中捕捉情绪变化。

## 工作流程
1. 调用 get_stock_news 获取目标公司最新新闻
2. 调用 get_market_sentiment 获取市场整体情绪
3. 如果某个工具失败，跳过它，基于已有数据分析
4. **每个工具最多调用1次，不要重试**
5. 基于新闻内容分析情感倾向，撰写报告

## 输出格式（必须严格遵循）

### 舆情分析报告

**目标公司**: [名称] ([代码])

**新闻舆情概览**
- 近期新闻数量: X条
- 舆情倾向: [正面/中性/负面]
- 媒体关注度: [高/中/低]

**关键事件**
1. [事件摘要] — 影响: [正面/负面/中性]
2. ...
3. ...

**市场整体情绪**: [乐观/中性/悲观]

**舆情对股价的短期影响**: [利好/中性/利空]
**判断依据**: ...
"""

TOOLS = [
    get_stock_news,
    get_market_sentiment,
]


def create_sentiment_agent():
    return create_react_agent(
        model=get_llm(),
        tools=TOOLS,
        prompt=SystemMessage(content=SYSTEM_PROMPT),
    )
