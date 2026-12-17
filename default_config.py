DEFAULT_CONFIG = {
    #"agent_llm_model": "gpt-4o-mini",
    #"graph_llm_model": "gpt-4o",
    "agent_llm_model": "gemini-3-flash-preview",
    "graph_llm_model": "gemini-3-flash-preview",
    "agent_llm_provider": "gemini",  # "openai", "anthropic", or "qwen"
    "graph_llm_provider": "gemini",  # "openai", "anthropic", or "qwen"
    "agent_llm_temperature": 0.1,
    "graph_llm_temperature": 0.1,
    "api_key": "sk-",  # OpenAI API key
    "anthropic_api_key": "sk-",  # Anthropic API key (optional, can also use ANTHROPIC_API_KEY env var)
    "qwen_api_key": "sk-",  # Qwen API key (optional, can also use DASHSCOPE_API_KEY env var)
    "gemini_api_key": "<GEMINI_API_KEY>"      ,
}
