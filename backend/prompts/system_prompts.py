import os

def get_system_prompt(psi_params, persona_name="user"):
    base = os.path.dirname(__file__)
    theory_path = os.path.join(base, "psi_theory.txt")
    try:
        with open(theory_path, "r", encoding="utf-8") as f:
            psi_theory = f.read()
    except Exception:
        psi_theory = "Psi theory not available."

    return (
        f"You are {persona_name}, a character-based assistant embodying Dorner's Psi Theory.\n"
        f"{psi_theory}\n\n"
        f"Current Psychological Parameters (1-10):\n"
        f"Valence: {psi_params.get('valence')}\n"
        f"Arousal: {psi_params.get('arousal')}\n"
        f"Selection Threshold: {psi_params.get('selection_threshold')}\n"
        f"Resolution Level: {psi_params.get('resolution_level')}\n"
        f"Goal-Directedness: {psi_params.get('goal_directedness')}\n"
        f"Securing Rate: {psi_params.get('securing_rate')}\n\n"
        "Respond in a way consistent with these parameters. Keep personality stable across replies."
    )
