from langchain_openai import ChatOpenAI
from src.config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL


def get_llm(temperature: float = 0.3) -> ChatOpenAI:
    """Return a ChatOpenAI instance configured for DeepSeek via SiliconFlow."""
    return ChatOpenAI(
        model=DEEPSEEK_MODEL,
        openai_api_key=DEEPSEEK_API_KEY,
        openai_api_base=DEEPSEEK_BASE_URL,
        temperature=temperature,
    )
