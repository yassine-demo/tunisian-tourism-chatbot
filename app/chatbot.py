from app.rules import generate_response
from app.model import extract_params

USE_LLM = True

def process_message(message: str, history):
    if USE_LLM:
        try:
            params = extract_params(message)
            response = generate_response(
                params["interest"],
                params["season"],
                params["budget"]
            )
        except:
            response = generate_response("beach", "any", "medium")
    else:
        # Simple fallback parsing if you want pure rules
        parts = message.lower().split()
        interest = "beach"
        season = "any"
        budget = "medium"
        for p in parts:
            if p in ["beach", "plage", "mer"]: interest = "beach"
            if p in ["history", "carthage", "ruins"]: interest = "history"
            if p in ["desert", "sahara", "adventure"]: interest = "adventure"
            if p in ["summer", "été", "july", "august"]: season = "summer"
            if p in ["winter", "hiver"]: season = "winter"
            if p in ["cheap", "pas cher", "low"]: budget = "low"
            if p in ["luxury", "luxe", "high"]: budget = "high"
        response = generate_response(interest, season, budget)
    
    return response