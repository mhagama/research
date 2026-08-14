recommendations = {

    "healthy": {
        "diagnosis": "The maize plant appears healthy.",
        "actions": [
            "Continue regular monitoring of the crop.",
            "Maintain proper irrigation and fertilization.",
            "Inspect leaves weekly for early signs of pests or diseases."
        ]
    },

    "aphid": {
        "diagnosis": "Aphid infestation detected.",
        "actions": [
            "Apply neem oil or recommended aphid insecticide.",
            "Encourage natural predators such as lady beetles.",
            "Remove heavily infested leaves if necessary.",
            "Monitor humidity levels as aphids thrive in mild conditions."
        ]
    },

    "streak_virus": {
        "diagnosis": "Maize Streak Virus symptoms detected.",
        "actions": [
            "Remove and destroy infected plants to prevent spread.",
            "Control leafhopper vectors using appropriate insecticides.",
            "Plant resistant maize varieties in future seasons.",
            "Avoid overlapping planting seasons which favor virus transmission."
        ]
    }

}


def generate_recommendation(predicted_class):

    result = recommendations[predicted_class]

    return {
        "diagnosis": result["diagnosis"],
        "actions": result["actions"]
    }