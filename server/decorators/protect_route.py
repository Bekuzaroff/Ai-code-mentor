from functools import wraps
import os

from flask import request
import jwt

from api_methods.auth.errors import JWTException


def protect_route(func):
    '''
    needed to protect routes from unauthorized users
        return: 
            user_id: int
    '''
    @wraps(func)
    def wrapper(*args, **kwargs):
        access_token = request.headers.get("Authorization").split()[1] # access token from client (request header)

        if not access_token: # no access token provided
            raise JWTException("you did not provide jwt access token")
        elif not isinstance(access_token, str):
            raise JWTException("jwt access token must be a string")

        SECRET = os.getenv("SECRET_KEY") # jwt secret
        payload = jwt.decode(access_token, SECRET, algorithms=["HS256"]) # decoding access token to get payload (user_id, username)

        if not payload: # no payload
            raise JWTException("you did not provide jwt payload")

        user_id = payload["user_id"]
        if not user_id:
            raise JWTException("you did not provide user_id")

        return func(user_id, *args, **kwargs) # return user_id to the route function

    return wrapper