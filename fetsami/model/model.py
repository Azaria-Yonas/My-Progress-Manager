from fetsami.model.anthropic_connector import AnthropicModel
from fetsami.model.gemini_connector import GeminiModel
from fetsami.model.openai_connector import OpenAIModel




def pick_reasoning(reasoning, provider):
    if provider == "OpenAI":
        return reasoning if reasoning in ("none", "minimal", "low", "medium", "high", "xhigh", "max") else "medium"
    if provider == "Anthropic":
        return reasoning if reasoning in ("low", "medium", "high", "xhigh", "max") else "medium"
    if provider == "Google":
        return reasoning.upper() if reasoning.upper() in ("MINIMAL", "LOW", "MEDIUM", "HIGH", "XHIGH") else "MEDIUM"





def create_model(config):
    provider = config["llm"]["provider"]
    key = config["llm"]["config"]["api_key"]
    model_name = config["llm"]["config"]["model"]["default"]
    reasoning = pick_reasoning(config["llm"]["config"]["reasoning"]["default"], provider)

    if provider == "OpenAI":
        return OpenAIModel(key, model_name, reasoning=reasoning)
    if provider == "Anthropic":
        return AnthropicModel(key, model_name)
    if provider == "Google":
        return GeminiModel(key, model_name)

    raise ValueError(f"Unknown provider: {provider}")



