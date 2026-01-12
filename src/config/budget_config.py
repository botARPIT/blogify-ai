from dataclasses import dataclass

@dataclass
class CostRecord:
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    cost_usd: int = 0
    
    
    
MODEL_PRICING = {
    "gemini-2.5-flast-lite": {
        "usd_per_1k_tokens": 0.00001
    },
    "gemini-2.5-flash": {
        "usd_per_1k_tokens": 0.00002
    }
}


def extract_cost_from_response(response, model_name: str) -> CostRecord:
    usage = response.usage_metadata 
    
    prompt_tokens = usage.prompt_token_count or 0
    completion_tokens = usage.canditate_token_count or 0
    total_tokens = usage.total_token_count or (prompt_tokens + completion_tokens)
    
    price_per_1k = MODEL_PRICING[model_name]["usd_per_1k_tokens"]
    cost = (total_tokens/1000) * price_per_1k
    
    
    return CostRecord(
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=total_tokens,
        cost_usd=cost
    )
    
    
OUTLINE_TOKEN_BUDGET = 800
OUTLINE_COST_BUDGET_USD = 0.002