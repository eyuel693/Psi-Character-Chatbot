default_psi_params = {
    "valence": 6,              
    "arousal": 7,              
    "selection_threshold": 7,  
    "resolution_level": 4,     
    "goal_directedness": 4,   
    "securing_rate": 4,       
}


def clamp(value, min_v=1, max_v=10):
    """
    Clamp a numeric value to a given range and convert to integer.
    """
    return max(min_v, min(max_v, int(round(value))))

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
    Compute basic emotional state on a 1–5 scale.
    Returns a dictionary with anger and sadness levels.
    """
    return {
        "anger": calculate_anger(psi_params),
        "sadness": calculate_sadness(psi_params),
    }

def evaluate_ffm_traits(psi_params, chat_history=None, ffm_memory=None, drift_rate=0.05):
    """
    Estimate Big Five personality traits derived from:
    - PSI parameters
    - Interaction history length
    - Optional prior FFM memory (for personality drift)

    Traits are slow-changing personality indicators (1–10).
    """
    chat_history = chat_history or []
    history_len = len(chat_history)
    interaction_factor = history_len // 6  

    openness = psi_params["resolution_level"] + psi_params["securing_rate"] * 0.5 + interaction_factor
    conscientiousness = psi_params["goal_directedness"] + psi_params["selection_threshold"] * 0.5
    extraversion = psi_params["arousal"] + (1 if psi_params["valence"] >= 6 else -1)
    agreeableness = psi_params["valence"] + (2 if psi_params["securing_rate"] <= 4 else 0)
    neuroticism = (10 - psi_params["goal_directedness"]) + (psi_params["arousal"] if psi_params["arousal"] > 6 else 0)

    ffm = {
        "Openness": clamp(openness),
        "Conscientiousness": clamp(conscientiousness),
        "Extraversion": clamp(extraversion),
        "Agreeableness": clamp(agreeableness),
        "Neuroticism": clamp(neuroticism),
    }

  
    if ffm_memory:
        for trait in ffm:
            ffm[trait] = clamp(
                ffm_memory[trait] + drift_rate * (ffm[trait] - ffm_memory[trait])
            )

    return ffm


def apply_personality_drift(ffm_memory, new_ffm, drift_rate=0.05):
    """
    Smoothly updates the stored personality memory toward the new FFM values.
    """
    updated_memory = {}
    for trait in new_ffm:
        updated_memory[trait] = clamp(
            ffm_memory.get(trait, new_ffm[trait]) + drift_rate * (new_ffm[trait] - ffm_memory.get(trait, new_ffm[trait]))
        )
    return updated_memory
