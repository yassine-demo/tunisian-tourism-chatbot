# app/rules.py
# Powerful rule-based recommendation engine for Tunisian Tourism Chatbot
# Handles 230+ real attractions - rich, natural, always varied responses

import json
import random
import os
from typing import List, Dict, Tuple

# Load the massive attractions dataset
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "attractions.json")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    ATTRACTIONS = json.load(f)

# Normalize user inputs
INTEREST_MAP = {
    "beach": "beach", "plage": "beach", "sea": "beach", "mer": "beach",
    "history": "history", "histoire": "history", "ruins": "history", "archeo": "history",
    "adventure": "adventure", "sahara": "adventure", "desert": "adventure", "star wars": "adventure",
    "culture": "culture", "medina": "culture", "village": "culture", "berber": "culture",
    "food": "food", "cuisine": "food", "eat": "food", "gastronomy": "food",
    "wellness": "wellness", "spa": "wellness", "thalasso": "wellness", "hammam": "wellness",
    "island": "islands", "islands": "islands", "djerba": "islands", "kerkennah": "islands",
    "nature": "nature", "park": "nature", "hiking": "nature", "mountains": "nature"
}

SEASON_MAP = {
    "summer": "summer", "été": "summer", "july": "summer", "august": "summer", "juin": "summer",
    "winter": "winter", "hiver": "winter", "december": "winter", "january": "winter",
    "spring": "spring", "printemps": "spring", "march": "spring", "april": "spring", "may": "spring",
    "fall": "fall", "autumn": "autumn", "automne": "fall", "september": "fall", "october": "fall"
}

BUDGET_MAP = {
    "low": "low", "cheap": "low", "budget": "low", "pas cher": "low", "économique": "low",
    "medium": "medium", "moyen": "medium", "normal": "medium", "standard": "medium",
    "high": "high", "luxury": "high", "luxe": "high", "premium": "high", "5 star": "high"
}

def normalize_inputs(interest: str, season: str, budget: str) -> Tuple[str, str, str]:
    interest = interest.strip().lower()
    season = season.strip().lower()
    budget = budget.strip().lower()
    
    norm_interest = next((v for k, v in INTEREST_MAP.items() if k in interest), "beach")
    norm_season = SEASON_MAP.get(season, "summer")
    norm_budget = BUDGET_MAP.get(budget, "medium")
    
    return norm_interest, norm_season, norm_budget

def get_recommendations(interest: str, season: str, budget: str) -> List[str]:
    """Return 2-4 varied recommendations from the massive dataset"""
    interest, season, budget = normalize_inputs(interest, season, budget)
    
    recommendations = []
    
    # Priority 1: Exact match (interest -> season -> budget)
    if interest in ATTRACTIONS:
        interest_data = ATTRACTIONS[interest]
        
        # Handle "any" season
        if season in interest_data:
            season_data = interest_data[season]
        elif "any" in interest_data:
            season_data = interest_data["any"]
        else:
            season_data = {}
        
        if budget in season_data:
            recommendations.extend(season_data[budget])
    
    # Priority 2: Fallback to "any" season if not found
    if len(recommendations) < 2 and interest in ATTRACTIONS and "any" in ATTRACTIONS[interest]:
        if budget in ATTRACTIONS[interest]["any"]:
            recommendations.extend(ATTRACTIONS[interest]["any"][budget])
    
    # Priority 3: Super fallback --> give something great anyway
    if len(recommendations) < 2:
        fallback = {
            "beach": ["Hammamet - the pearl of the Mediterranean", "Djerba Island - flamingos and paradise beaches"],
            "history": ["Carthage - where Hannibal walked", "El Jem - 3rd largest Roman amphitheater in the world"],
            "adventure": ["Sahara Desert near Douz", "Matmata - underground Star Wars homes"]
        }
        recommendations.extend(fallback.get(interest, ["Sidi Bou Said - the blue and white dream village"]))
    
    # Shuffle and return 2-4 unique options
    random.shuffle(recommendations)
    return recommendations[:random.randint(2, 4)]

def generate_response(interest: str, season: str, budget: str) -> str:
    """Generate a rich, warm, natural Tunisian-style response"""
    interest, season, budget = normalize_inputs(interest, season, budget)
    
    recs = get_recommendations(interest, season, budget)
    
    # Capitalize nicely
    pretty_interest = interest.capitalize()
    pretty_season = season.capitalize()
    pretty_budget = budget.capitalize() if budget != "high" else "Luxury"
    
    intro_phrases = [
        f"Ahla w sahla! For your {pretty_budget.lower()} budget {pretty_interest} trip in {pretty_season}, I recommend:",
        f"Welcome to Tunisia! Here are the best spots for {pretty_interest} in {pretty_season} ({pretty_budget} budget):",
        f"Marhba! Tunisia is perfect for {pretty_interest} in {pretty_season}. Here are my top picks:",
        f"Yatik saha! For {pretty_season} in Tunisia with a {pretty_budget.lower()} budget, don't miss:",
        f"Bienvenue! Tunisia shines in {pretty_season}. Here are amazing {pretty_interest} options:"
    ]
    
    outro_phrases = [
        "Tunisia is waiting for you with open arms! 🇹🇳✨",
        "You'll fall in love with our beautiful country! ❤️",
        "Come experience the real Tunisia - you'll never forget it!",
        "Insha'Allah you'll visit soon - Tunisia misses you already!",
        "Book your ticket now - the best of Tunisia awaits! ✈️"
    ]
    
    response = f"🌟 {random.choice(intro_phrases)}\n\n"
    for i, rec in enumerate(recs, 1):
        response += f"• {rec}\n"
    
    response += f"\n{random.choice(outro_phrases)}"
    
    return response

