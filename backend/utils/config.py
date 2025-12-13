import os
from dotenv import load_dotenv


DEFAULT_PSI = {
    "valence": 6,
    "arousal": 7,
    "selection_threshold": 7,
    "resolution_level": 2,
    "goal_directedness": 2,
    "securing_rate": 4,
}

DEFAULT_FFM = {
    "openness": 6,
    "conscientiousness": 6,
    "extraversion": 5,
    "agreeableness": 6,
    "neuroticism": 4,
}


def load_config(app=None):
    load_dotenv()

    if app is not None:
        app.config["OLLAMA_MODEL"] = os.getenv("OLLAMA_MODEL", "llama3")
        app.config["SESSION_ID_DEFAULT"] = os.getenv(
            "SESSION_ID_DEFAULT", "default"
        )

        # Expose defaults for runtime access if needed
        app.config["DEFAULT_PSI"] = DEFAULT_PSI
        app.config["DEFAULT_FFM"] = DEFAULT_FFM


def get_config(key, default=None):
    return os.getenv(key, default)
