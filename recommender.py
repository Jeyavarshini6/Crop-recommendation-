# recommender.py
def rule_based_recommend(season, soil, rainfall=None, temperature=None):
    """
    Simple rule-based recommender used as fallback.
    season, soil: already lowercase strings
    rainfall, temperature: optional numeric inputs
    """
    rules = {
        "summer": {
            "red": "Groundnut, Millets, Cotton",
            "black": "Cotton, Sorghum, Maize",
            "loamy": "Sugarcane, Sunflower, Vegetables",
            "sandy": "Millets, Groundnut"
        },
        "winter": {
            "red": "Wheat, Barley, Mustard",
            "black": "Gram, Wheat, Jowar",
            "loamy": "Potato, Tomato, Wheat",
            "sandy": "Carrot, Beetroot, Mustard"
        },
        "rainy": {
            
            "red": "Paddy, Maize, Red Gram",
            "black": "Soybean, Cotton, Paddy",
            "loamy": "Paddy, Sugarcane, Vegetables",
            "sandy": "Millets, Maize"
        }
    }

    if season not in rules:
        return "Invalid season (use: Summer, Winter, Rainy)."

    if soil not in rules[season]:
        return "Invalid soil type (use: Red, Black, Loamy, Sandy)."

    return rules[season][soil]
