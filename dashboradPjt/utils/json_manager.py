import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
FILE = os.path.join(BASE_DIR, 'db', 'memos.json')

def load_memos():
    try:
        with open(FILE, encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}
    
def save_memos(memos):

    with open(FILE, 'w', encoding='utf-8') as f:
        json.dump(
            memos,
            f,
            ensure_ascii= False,
            indent=4
        )
