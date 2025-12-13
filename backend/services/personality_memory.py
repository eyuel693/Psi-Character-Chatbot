import json
import os
import random

MEMORY_FILE = "personality_memory.json"

class PersonalityMemory:
    def __init__(self, memory_file=MEMORY_FILE):
        self.memory_file = memory_file
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def save_memory(self):
        with open(self.memory_file, "w", encoding="utf-8") as f:
            json.dump(self.memory, f, indent=2)

    def get_personality(self, session_id="default"):
        return self.memory.get(session_id, {})

    def update_personality(self, session_id="default", psi_params=None, ffm_traits=None):
        self.memory[session_id] = {
            "psi_params": psi_params or {},
            "ffm_traits": ffm_traits or {}
        }
        self.save_memory()

    def drift_personality(self, session_id="default", drift_strength=0.05):
        """Apply minor changes to PSI and FFM values over time"""
        personality = self.memory.get(session_id, {})
        psi = personality.get("psi_params", {})
        ffm = personality.get("ffm_traits", {})

        for key in psi:
            psi[key] = min(10, max(1, psi[key] + random.uniform(-drift_strength, drift_strength)))

        for key in ffm:
            ffm[key] = min(10, max(1, ffm[key] + random.uniform(-drift_strength, drift_strength)))

        self.update_personality(session_id, psi, ffm)
        return psi, ffm
