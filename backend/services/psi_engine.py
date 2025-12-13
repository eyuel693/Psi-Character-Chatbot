
default_psi_params = {
    "valence": 6,             
    "arousal": 7,              
    "selection_threshold": 7,  
    "resolution_level": 4,     
    "goal_directedness": 4,    
    "securing_rate": 4,        
}


def clamp(value, min_v=1, max_v=10):
    return max(min_v, min(max_v, int(value)))


def calculate_anger(psi):
    """
    Anger increases with:
    - High arousal
    - High selection threshold (rigidity)
    - Low valence (negative affect)
    """
    raw = (psi["arousal"] + psi["selection_threshold"] - psi["valence"]) / 2
    return clamp(raw, 1, 5)


def calculate_sadness(psi):
    """
    Sadness increases with:
    - Low arousal
    - Low goal-directedness
    """
    raw = ((10 - psi["arousal"]) + (10 - psi["goal_directedness"])) / 4
    return clamp(raw, 1, 5)


def calculate_emotions(psi_params):
    """
    Return basic emotional state (1–5 scale)
    """
    return {
        "anger": calculate_anger(psi_params),
        "sadness": calculate_sadness(psi_params),
    }


def evaluate_ffm_traits(psi_params, chat_history):
    """
    Estimate Big Five personality traits (1–10 scale)
    derived from Psi parameters and interaction history.

    These are TRAITS (slow-changing), not emotions.
    """

    history_len = len(chat_history) if chat_history else 0
    interaction_factor = history_len // 6  
    openness = (
        psi_params["resolution_level"]
        + psi_params["securing_rate"] * 0.5
        + interaction_factor
    )

    conscientiousness = (
        psi_params["goal_directedness"]
        + psi_params["selection_threshold"] * 0.5
    )


    extraversion = (
        psi_params["arousal"]
        + (1 if psi_params["valence"] >= 6 else -1)
    )


    agreeableness = (
        psi_params["valence"]
        + (2 if psi_params["securing_rate"] <= 4 else 0)
    )

    neuroticism = (
        (10 - psi_params["goal_directedness"])
        + (psi_params["arousal"] if psi_params["arousal"] > 6 else 0)
    )

    return {
        "Openness": clamp(openness),
        "Conscientiousness": clamp(conscientiousness),
        "Extraversion": clamp(extraversion),
        "Agreeableness": clamp(agreeableness),
        "Neuroticism": clamp(neuroticism),
    }
