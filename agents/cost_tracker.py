INPUT_COST = 0.00000025
OUTPUT_COST = 0.00000125

total_tokens = {"input": 0, "output": 0}

def track(input_tokens: int, output_tokens: int):
    total_tokens["input"] += input_tokens
    total_tokens["output"] += output_tokens

def get_cost() -> dict:
    cost = (total_tokens["input"] * INPUT_COST) + (total_tokens["output"] * OUTPUT_COST)
    return {
        "input_tokens": total_tokens["input"],
        "output_tokens": total_tokens["output"],
        "total_cost": round(cost, 4)
    }

def reset():
    total_tokens["input"] = 0
    total_tokens["output"] = 0