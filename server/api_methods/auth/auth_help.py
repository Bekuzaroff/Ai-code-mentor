from datetime import datetime, timedelta
import os

import bcrypt
import jwt


def hash_password(password):
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt() # generation of salt (random symbols against the brootforce)
    password_bytes = bcrypt.hashpw(password_bytes, salt)
    return password_bytes.decode("utf-8")

def password_correct(ps, ps_from_db):
    pswrd_bytes = ps.encode("utf-8") # bytes of user enterted password
    hashed_pswrd_bytes = ps_from_db.encode("utf-8") # bytes of hash in db

    pswrds_match =  bcrypt.checkpw(pswrd_bytes, hashed_pswrd_bytes) # checks the match

    return pswrds_match

def generate_jwt(payload):
    # JWT GENERATION />
    payload["exp"] = datetime.now() + timedelta(hours=2400) # giving big expiration time for refresh token
    SECRET = os.getenv("SECRET_KEY") # jwt secret
    access_token = jwt.encode(payload, SECRET, "HS256")
    return access_token