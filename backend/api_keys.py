import secrets
from database import db
from models import APIKey

def generate_key(user_id):
    key = secrets.token_hex(24)
    k = APIKey(key=key, user_id=user_id)
    db.session.add(k)
    db.session.commit()
    return key
