# recommendation_engine.py

import os
import random
from openai import OpenAI

# --- Secure API Key (DO NOT hardcode) ---
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# --- Human-readable labels ---
LABELS = {
    "maize_healthy": "Healthy Maize",
    "maize_leaf_aphid": "Aphid Infestation",
    "maize_streak_virus": "Maize Streak Virus"
}

# --- Rule-Based Knowledge Base ---
RULES = {
    "maize_healthy": [
        "continue regular field monitoring",
        "maintain proper irrigation and nutrient supply",
        "follow good agronomic practices"
    ],
    "maize_leaf_aphid": [
        "apply recommended insecticides",
        "encourage natural predators",
        "monitor aphid population regularly"
    ],
    "maize_streak_virus": [
        "remove infected plants early",
        "use resistant maize varieties",
        "control insect vectors such as leafhoppers",
        "maintain field hygiene"
    ]
}

# --- Step 1: Get structured actions ---
def get_actions(predicted_class):
    return RULES.get(predicted_class, ["no recommendation available"])

# --- Step 2: Build GPT prompt ---
def build_prompt(disease, actions, context=None):
    context_text = ""
    if context:
        context_text = f"\nContext: {context}"

    return f"""
You are an agricultural expert.

Disease: {disease}
Recommended actions:
{chr(10).join(f"- {a}" for a in actions)}

{context_text}

Generate a short, clear, farmer-friendly recommendation.
Do NOT add new advice.
"""

# --- Step 3: Fallback (works without GPT) ---
def fallback_recommendation(actions):
    templates = [
        "To manage this condition, {}.",
        "Recommended actions include {}.",
        "You should {} to control the situation.",
        "Suggested steps are {}."
    ]

    if len(actions) > 1:
        action_text = ", ".join(actions[:-1]) + " and " + actions[-1]
    else:
        action_text = actions[0]

    return random.choice(templates).format(action_text)

# --- Optional: Cache (avoid repeated API calls) ---
_cache = {}

# --- Step 4: Main function ---
def generate_recommendation(predicted_class, context=None):
    key = (predicted_class, str(context))

    # Return cached result if available
    if key in _cache:
        return _cache[key]

    actions = get_actions(predicted_class)
    disease_name = LABELS.get(predicted_class, predicted_class)

    # If no API key → use fallback directly
    if not os.getenv("OPENAI_API_KEY"):
        result = fallback_recommendation(actions)
        _cache[key] = result
        return result

    prompt = build_prompt(disease_name, actions, context)

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an agricultural advisory assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        result = response.choices[0].message.content.strip()

    except Exception as e:
        print("⚠️ GPT failed, using fallback:", e)
        result = fallback_recommendation(actions)

    _cache[key] = result
    return result


# --- Quick test (optional) ---
if __name__ == "__main__":
    test_class = "maize_streak_virus"
    context = {"location": "Morogoro", "weather": "High humidity"}

    print("Prediction:", test_class)
    print("Recommendation:", generate_recommendation(test_class, context))