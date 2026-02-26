from __future__ import annotations

from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.service_account import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth import default
import pickle


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

TOKEN_FILE = Path(__file__).parent / "token.pickle"
CREDENTIALS_FILE = Path(__file__).parent / "credentials.json"


def authenticate() -> Credentials:
    """Autentica usando OAuth2 com a conta Google pessoal."""
    
    # Se já tem token, usa ele
    if TOKEN_FILE.exists():
        with open(TOKEN_FILE, "rb") as token:
            creds = pickle.load(token)
            if creds and creds.valid:
                return creds
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
                _save_token(creds)
                return creds
    
    # Se não tem token, faz login
    flow = InstalledAppFlow.from_client_secrets_file(
        str(CREDENTIALS_FILE), SCOPES
    )
    creds = flow.run_local_server(port=0)
    _save_token(creds)
    return creds


def _save_token(creds: Credentials) -> None:
    with open(TOKEN_FILE, "wb") as token:
        pickle.dump(creds, token)
