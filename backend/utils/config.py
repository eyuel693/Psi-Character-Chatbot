import os
from dotenv import load_dotenv

def load_config(app=None):
    load_dotenv()
    if app is not None:
        app.config['OLLAMA_MODEL'] = os.getenv('OLLAMA_MODEL', 'llama3')
        app.config['SESSION_ID_DEFAULT'] = os.getenv('SESSION_ID_DEFAULT', 'default')

def get_config(key, default=None):
    return os.getenv(key, default)
