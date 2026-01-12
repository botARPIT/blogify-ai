def run_outline_agent_with_guard(
    agent,
    model_name: str, 
    topic: str, 
    max_retries: int = 2
    ) -> tuple[schemas.OutlineSchema, budgetConfig.CostRecord]:
    accumulated_cost = budgetConfig.CostRecord()
    last_error = None
    
    for attempt in range(max_retries + 1):
        response = agent.run({"topic": topic})
        
        # Extract cost
        cost_record = budgetConfig.extract_cost_from_response(response, model_name)
        
        accumulated_cost.prompt_tokens += cost_record.prompt_tokens
        accumulated_cost.completion_tokens += cost_record.completion_tokens
        accumulated_cost.total_tokens += cost_record.total_tokens
        accumulated_cost.cost_usd += cost_record.cost_usd
        
        
        # Enforce budget
        if accumulated_cost.total_tokens > budgetConfig.OUTLINE_TOKEN_BUDGET:
            raise RuntimeError(
                f"Outline token budget exceeded: ",
                f"{accumulated_cost.total_tokens} tokens"
            )
            
        if accumulated_cost.cost_usd > budgetConfig.OUTLINE_COST_BUDGET_USD:
            raise RuntimeError(
                f"Outline cost budget exceeded: ${accumulated_cost.cost_usd: .5f}"
            )
            
        # Validate schema
        try:
            return schemas.OutlineSchema.model_validate(response)
        except Exception as e:
            last_error = e
            print(f"[Retry {attempt}] Schema error:", e)
            
    raise RuntimeError(
        f"Outline generation failed after retries."
        f"Cost so far: {accumulated_cost.cost_usd: 5f}."
        f"Last Error: {last_error}"
    )
    