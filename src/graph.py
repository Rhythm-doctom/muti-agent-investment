"""LangGraph workflow orchestrating the multi-agent investment analysis pipeline."""

from __future__ import annotations

import operator
from typing import Annotated, TypedDict

from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END, StateGraph

from src.agents.cio_agent import create_cio_agent
from src.agents.financial_agent import create_financial_agent
from src.agents.industry_agent import create_industry_agent
from src.agents.macro_agent import create_macro_agent
from src.agents.risk_agent import create_risk_agent
from src.agents.sentiment_agent import create_sentiment_agent

AGENT_RECURSION_LIMIT = 30


class AnalysisState(TypedDict):
    stock_code: str
    macro_report: str
    industry_report: str
    financial_report: str
    sentiment_report: str
    risk_report: str
    final_report: str
    status: Annotated[list[str], operator.add]


def _extract_text(result: dict) -> str:
    """Pull the final AI text content out of a react-agent result."""
    messages = result.get("messages", [])
    for msg in reversed(messages):
        if isinstance(msg, AIMessage) and msg.content and not getattr(msg, "tool_calls", []):
            return msg.content
    for msg in reversed(messages):
        if hasattr(msg, "content") and msg.content:
            return msg.content
    return "（该Agent未产出分析内容）"


def _run_agent_sync(agent, prompt: str) -> str:
    try:
        result = agent.invoke(
            {"messages": [HumanMessage(content=prompt)]},
            config={"recursion_limit": AGENT_RECURSION_LIMIT},
        )
        return _extract_text(result)
    except Exception as e:
        return f"（Agent执行出错: {e}）"


# ── Node functions ────────────────────────────────────────────────

def run_macro(state: AnalysisState) -> dict:
    agent = create_macro_agent()
    prompt = (
        f"请对当前中国宏观经济环境进行全面分析，"
        f"特别关注对A股股票 {state['stock_code']} 所在行业的影响。"
    )
    return {
        "macro_report": _run_agent_sync(agent, prompt),
        "status": ["宏观分析完成"],
    }


def run_industry(state: AnalysisState) -> dict:
    agent = create_industry_agent()
    prompt = (
        f"请对A股股票 {state['stock_code']} 所在行业进行深度分析，"
        f"包括行业景气度、竞争格局、资金流向和发展趋势。"
    )
    return {
        "industry_report": _run_agent_sync(agent, prompt),
        "status": ["行业分析完成"],
    }


def run_financial(state: AnalysisState) -> dict:
    agent = create_financial_agent()
    prompt = (
        f"请对A股股票 {state['stock_code']} 进行全面的财务分析，"
        f"包括盈利能力、成长性、偿债能力和现金流质量。"
    )
    return {
        "financial_report": _run_agent_sync(agent, prompt),
        "status": ["财务分析完成"],
    }


def run_sentiment(state: AnalysisState) -> dict:
    agent = create_sentiment_agent()
    prompt = (
        f"请分析A股股票 {state['stock_code']} 的最新舆情状况，"
        f"包括新闻动态、市场情绪和舆论倾向。"
    )
    return {
        "sentiment_report": _run_agent_sync(agent, prompt),
        "status": ["舆情分析完成"],
    }


def run_risk(state: AnalysisState) -> dict:
    agent = create_risk_agent()
    prompt = (
        f"请对A股股票 {state['stock_code']} 进行全面的风险评估，"
        f"包括估值风险、技术面风险、财务风险和流动性风险。"
    )
    return {
        "risk_report": _run_agent_sync(agent, prompt),
        "status": ["风险评估完成"],
    }


def run_cio(state: AnalysisState) -> dict:
    agent = create_cio_agent()
    prompt = (
        f"以下是你的分析团队对A股股票 {state['stock_code']} 的5份研究报告，"
        f"请综合所有报告，产出最终的投资备忘录。\n\n"
        f"--- 宏观经济分析报告 ---\n{state['macro_report']}\n\n"
        f"--- 行业分析报告 ---\n{state['industry_report']}\n\n"
        f"--- 财务分析报告 ---\n{state['financial_report']}\n\n"
        f"--- 舆情分析报告 ---\n{state['sentiment_report']}\n\n"
        f"--- 风险评估报告 ---\n{state['risk_report']}"
    )
    return {
        "final_report": _run_agent_sync(agent, prompt),
        "status": ["CIO决策完成"],
    }


# ── Build the graph ───────────────────────────────────────────────

def build_graph() -> StateGraph:
    """Construct and compile the multi-agent analysis graph."""
    graph = StateGraph(AnalysisState)

    graph.add_node("macro", run_macro)
    graph.add_node("industry", run_industry)
    graph.add_node("financial", run_financial)
    graph.add_node("sentiment", run_sentiment)
    graph.add_node("risk", run_risk)
    graph.add_node("cio", run_cio)

    # Fan-out: all 5 analysts start from entry
    graph.set_entry_point("macro")
    graph.add_edge("macro", "industry")
    graph.add_edge("industry", "financial")
    graph.add_edge("financial", "sentiment")
    graph.add_edge("sentiment", "risk")

    # After all analysts finish, CIO synthesises
    graph.add_edge("risk", "cio")
    graph.add_edge("cio", END)

    return graph.compile()


def run_analysis(stock_code: str) -> AnalysisState:
    """Run the full multi-agent analysis for a given stock code."""
    app = build_graph()
    initial_state: AnalysisState = {
        "stock_code": stock_code,
        "macro_report": "",
        "industry_report": "",
        "financial_report": "",
        "sentiment_report": "",
        "risk_report": "",
        "final_report": "",
        "status": [f"开始分析股票 {stock_code}"],
    }
    return app.invoke(initial_state)


def run_analysis_stream(stock_code: str):
    """Yield (node_name, state_update) pairs for streaming UI."""
    app = build_graph()
    initial_state: AnalysisState = {
        "stock_code": stock_code,
        "macro_report": "",
        "industry_report": "",
        "financial_report": "",
        "sentiment_report": "",
        "risk_report": "",
        "final_report": "",
        "status": [f"开始分析股票 {stock_code}"],
    }
    for event in app.stream(initial_state, stream_mode="updates"):
        yield event
