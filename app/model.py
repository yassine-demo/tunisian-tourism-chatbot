from transformers import pipeline
from typing import Dict

# Uses google/flan-t5-small directly with a smart prompt
parser = pipeline(
    "text2text-generation",
    model="google/flan-t5-small",
    max_new_tokens=50,
    temperature=0.1
)

def extract_params(user_query: str) -> Dict[str, str]:
    prompt = f"""
    Extract travel preferences from this sentence and answer ONLY in this format:
    interest:___,season:___,budget:___
    Sentence: {user_query}
    """
    result = parser(prompt)[0]["generated_text"].lower()
    
    params = {"interest": "beach", "season": "any", "budget": "medium"}
    for part in result.replace("\n", ",").split(","):
        if ":" in part:
            key, value = part.split(":", 1)
            key = key.strip()
            value = value.strip()
            if key in params:
                params[key] = value
    return params

#test 
if __name__ == "__main__":
    tests = [
        "cheap beach in july",
        "luxury desert adventure in winter",
        "je veux visiter carthage pas cher",
        "family spa weekend"
    ]
    for q in tests:
        print(q, "→", extract_params(q))