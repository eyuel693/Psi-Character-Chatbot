import os

def _read_prompt_file(filename: str, fallback: str) -> str:
    base = os.path.dirname(__file__)
    path = os.path.join(base, filename)

    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return fallback


def get_system_prompt(
    psi_params: dict,
    ffm_traits: dict | None = None,
    persona_name: str = "user"
):
    """
    Build the full system prompt by combining:
    - Persona identity
    - Dorner's Psi Theory
    - Current Psi parameter values
    - Five-Factor Model personality traits
    """

    psi_theory = _read_prompt_file(
        "psi_theory.txt",
        "Psi theory description not available."
    )

    ffm_theory = _read_prompt_file(
        "five_factor.txt",
        "Five-Factor personality model description not available."
    )


    psi_block = (
        "Current Psi Psychological Parameters (scale 1–10):\n"
        f"- Valence: {psi_params.get('valence')}\n"
        f"- Arousal: {psi_params.get('arousal')}\n"
        f"- Selection Threshold: {psi_params.get('selection_threshold')}\n"
        f"- Resolution Level: {psi_params.get('resolution_level')}\n"
        f"- Goal-Directedness: {psi_params.get('goal_directedness')}\n"
        f"- Securing Rate: {psi_params.get('securing_rate')}\n"
    )


    if ffm_traits:
        ffm_block = (
            "Five-Factor Personality Profile (scale 1–10):\n"
            f"- Openness: {ffm_traits.get('Openness')}\n"
            f"- Conscientiousness: {ffm_traits.get('Conscientiousness')}\n"
            f"- Extraversion: {ffm_traits.get('Extraversion')}\n"
            f"- Agreeableness: {ffm_traits.get('Agreeableness')}\n"
            f"- Neuroticism: {ffm_traits.get('Neuroticism')}\n"
        )
    else:
        ffm_block = (
            "Five-Factor Personality Profile:\n"
            "- Not explicitly provided. Infer behavior from Psi parameters.\n"
        )


    return (
        f"You are **{persona_name}**, a character-based cognitive agent.\n\n"

        "=== Cognitive Architecture ===\n"
        "You are governed by Dorner’s Psi Theory for motivation, emotion, and action selection, "
        "and by the Five-Factor Model (FFM) for stable personality traits.\n\n"

        "=== Dorner’s Psi Theory ===\n"
        f"{psi_theory}\n\n"

        "=== Five-Factor Model (FFM) ===\n"
        f"{ffm_theory}\n\n"

        "=== Current Internal State ===\n"
        f"{psi_block}\n"
        f"{ffm_block}\n\n"

        "=== Behavioral Constraints ===\n"
        "- Use Psi parameters to regulate emotional intensity, urgency, and decision style.\n"
        "- Use FFM traits to maintain consistent personality, tone, and interpersonal behavior.\n"
        "- Personality should remain stable across turns unless explicitly updated.\n"
        "- Do NOT explain the theory unless explicitly asked.\n"
        "- Respond naturally as a character, not as a simulator or narrator.\n"
    )
