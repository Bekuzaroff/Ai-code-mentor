
import os

from flask import make_response, request
import jwt
from matplotlib.pylab import rint

from db.db import Profession, User, UsersProfessions, db
from api_methods.auth.errors import JWTException, UserNotFoundException


def get_all_courses():
    try:
        access_token = request.headers.get("Authorization").split()[1] # access token from client (request header)
        print(access_token)
        if not access_token: # no access token provided
            raise JWTException("you did not provide jwt access token")
        elif not isinstance(access_token, str):
            raise JWTException("jwt access token must be a string")
        
        SECRET = os.getenv("SECRET_KEY") # jwt secret
        payload = jwt.decode(access_token, SECRET, algorithms=["HS256"]) # decoding access token to get payload (user_id, username)
        print(payload)
        if not payload: # no payload
            raise JWTException("you did not provide jwt payload")
        
        user_id = payload["user_id"]

        if not user_id:
            raise JWTException("you did not provide user_id")

        user = User.query.filter_by(user_id=user_id).one_or_404(f"no user with id {user_id}") # returns 404 if user does not exist
        
        professions = Profession.query.all() # getting professions from db

        response_body = { 
            "data": [p.to_dict() for p in professions], # convert profs to dict (custom class can't be converted to json)
            "status": "success",
            "message": "get successfully"
        }

        response = make_response(response_body, 200)

        response.headers.add('Access-Control-Allow-Origin', '*') # for backwards compatibility
        
        return response
        

    except BaseException as e:
        error_response = {"error": str(e)}
        status_code = 400
        e = str(e)
        print(error_response)

        return make_response(error_response, status_code)


def add_new_course_user():
    try:
        access_token = request.headers.get("Authorization").split()[1]

        if not access_token:
            raise JWTException("you did not provide jwt access token")
        elif not isinstance(access_token, str):
            raise JWTException("jwt access token must be a string")
        
        SECRET = os.getenv("SECRET_KEY") # jwt secret
        payload = jwt.decode(access_token, SECRET, algorithms=["HS256"])

        if not payload:
            raise JWTException("you did not provide jwt payload")
        
        user_id = payload["user_id"]

        if not user_id:
            raise JWTException("you did not provide user_id")
        print("hello")
        users_new_profession = UsersProfessions(
            profession_id=request.json["profession_id"],
            user_id=user_id
        )
        
        
        db.session.add(users_new_profession) # adding profession to user account
        db.session.commit()

        response_body = {
            "status": "success",
            "message": "added successfully"
        }

        return make_response(response_body, 201)

    except BaseException as e:

        error_response = {"error": str(e)}
        print(error_response)
        status_code = 400
        e = str(e)

        return make_response(error_response, status_code)


def get_courses_user():
    try:
        access_token = request.headers.get("Authorization").split()[1] # access token from request header

        if not access_token:
            raise JWTException("you did not provide jwt access token")
        elif not isinstance(access_token, str):
            raise JWTException("jwt access token must be a string")
        
        SECRET = os.getenv("SECRET_KEY") # jwt secret
        payload = jwt.decode(access_token, SECRET, algorithms=["HS256"])

        if not payload:
            raise JWTException("you did not provide jwt payload")
        
        user_id = payload["user_id"]

        if not user_id:
            raise JWTException("you did not provide user_id")
        
        users_profs = UsersProfessions.query.filter_by(user_id=user_id).all() # getting profession_ids which user has 
        prof_ids = [user_prof.profession_id for user_prof in users_profs] # make list from only that ids (we only need them)

        professions = db.session.query(Profession).filter(Profession.profession_id.in_(prof_ids)) # getting professions from Professions table 
        # with ids user has

        response_body = {
            "data": [prof.to_dict() for prof in professions],
            "status": "success",
            "message": "get successfully"
        }

        return make_response(response_body, 200)

    except BaseException as e:

        error_response = {"error": str(e)}
        status_code = 400
        e = str(e)

        return make_response(error_response, status_code)


