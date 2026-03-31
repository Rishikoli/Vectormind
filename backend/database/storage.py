import json
import os
from typing import List, Dict
from models.pipeline import FinalVectorMindResponse

STORAGE_FILE = "database/sessions.json"

def save_session(session: FinalVectorMindResponse):
    """
    Saves a session to the persistent JSON store.
    """
    os.makedirs(os.path.dirname(STORAGE_FILE), exist_ok=True)
    sessions = []
    if os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, "r") as f:
            try:
                sessions = json.load(f)
            except:
                sessions = []
    
    sessions.append(session.dict())
    with open(STORAGE_FILE, "w") as f:
        json.dump(sessions, f, indent=2)

def list_sessions() -> List[Dict]:
    """
    Lists all saved sessions.
    """
    if not os.path.exists(STORAGE_FILE):
        return []
    with open(STORAGE_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return []
