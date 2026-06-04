import json
import os
from config import SAVE_FILE


def load_state():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE) as f:
                return json.load(f)
        except:
            pass
    return {}


def save_state(state):
    with open(SAVE_FILE, "w") as f:
        json.dump(state, f, indent=2)
