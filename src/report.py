"""Render the final analysis state into a formatted investment memo."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.graph import AnalysisState


def render_memo(state: AnalysisState) -> str:
    """Return the CIO's final report (already formatted by the agent)."""
    return state.get("final_report", "（未生成投资备忘录）")


def render_individual_reports(state: AnalysisState) -> dict[str, str]:
    """Return each analyst's report keyed by role name."""
    return {
        "宏观经济分析": state.get("macro_report", ""),
        "行业研究分析": state.get("industry_report", ""),
        "财务分析": state.get("financial_report", ""),
        "舆情分析": state.get("sentiment_report", ""),
        "风险评估": state.get("risk_report", ""),
    }
