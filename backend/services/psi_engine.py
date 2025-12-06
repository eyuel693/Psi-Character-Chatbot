# psi_engine.py - calculate emotional metrics and FFM mapping

default_psi_params = {
    "valence": 6,
    "arousal": 7,
    "selection_threshold": 7,
    "resolution_level": 4,
    "goal_directedness": 4,
    "securing_rate": 4,
}

def calculate_anger(psi_params):
    return min(5, max(1, (psi_params['arousal'] + psi_params['selection_threshold'] - psi_params['valence']) // 2))

def calculate_sadness(psi_params):
    return min(5, max(1, (10 - psi_params['arousal'] + 10 - psi_params['goal_directedness']) // 4))

def calculate_emotions(psi_params):
    return {
        "anger": calculate_anger(psi_params),
        "sadness": calculate_sadness(psi_params)
    }

def evaluate_ffm_traits(psi_params, chat_history):
    history_length = len(chat_history) if chat_history else 0
    openness = min(10, max(1, int((psi_params.get('resolution_level',4) + psi_params.get('securing_rate',4) + history_length//5))))
    conscientiousness = min(10, max(1, int(psi_params.get('selection_threshold',4) + psi_params.get('goal_directedness',4) - 2)))
    extraversion = min(10, max(1, int(psi_params.get('arousal',4) + (0 if psi_params.get('valence',5) >= 5 else 2))))
    agreeableness = min(10, max(1, int(psi_params.get('valence',5) + (history_length % 3))))
    neuroticism = min(10, max(1, int(10 - psi_params.get('goal_directedness',4) + (psi_params.get('arousal',4) if psi_params.get('arousal',4) > 5 else 0))))

    return {
        "Openness": openness,
        "Conscientiousness": conscientiousness,
        "Extraversion": extraversion,
        "Agreeableness": agreeableness,
        "Neuroticism": neuroticism
    }
