from datetime import datetime, timedelta

from flask import request, make_response

from db.db import Users, db

from api_methods.auth.auth_help import generate_jwt, hash_password, password_correct
from api_methods.auth.errors import WrongPasswordException

def signup_user():
    try:
        username = request.json["username"] # all the user fields |
        password = request.json["pswrd"]

        # crypting password
        password = hash_password(password)

        date_created = datetime.now()

        
        user = Users(username=username, pswrd=password, create_date=date_created) # user row to add to db

        db.session.add(user) # adding and committing to db
        db.session.commit()

        # JWT GENERATION />
        payload = {
            "user_id": user.user_id,
            "username": username # payload for jwt
        }
        access_token = generate_jwt(payload)

        response_body = {
            "access_token": access_token,
            "status": "success",
            "message": "created successfully"
        }

        return make_response(response_body, 201)
    
    except BaseException as e: # all the user and server errors handling |
        error_response = {}
        status_code = None

        if "psycopg2.errors.UniqueViolation" in e.args[0]: # user already exists error
            error_response = {
                "status": "fail",
                "message": f"user with name '{request.json["username"]}' already exists"
            }
            status_code = 400

        return make_response(error_response, status_code)
    
def signin_user():
    try:
        username = request.json["username"]
        password = request.json["pswrd"]

        user = Users.query.filter_by(username=username).one_or_404()

        if not password_correct(password, user.pswrd): # checks if entered password is correct like in db
            raise WrongPasswordException("wrong password")
        

        payload = {
            "user_id": user.user_id,
            "username": username # payload for jwt
        }
        access_token = generate_jwt(payload)

        response_body = {
            "access_token": access_token,
            "status": "success",
            "message": "signin successfully"
        }

        return make_response(response_body, 200)

    except BaseException as e:
        error_response = {"error": str(e)}
        status_code = None
        e = str(e)

        if "404 Not Found" in e: # user already exists error
            error_response = {
                "status": "fail",
                "message": f"user with name '{request.json["username"]}' does not exist"
            }
            status_code = 404
        elif "wrong password" in e:
            error_response = {
                "status": "fail",
                "message": f"your password is wrong"
            }
            status_code = 400

        return make_response(error_response, status_code)
    
def greet():
    return {
        "message": "hello! this is backend for my pet-project"
    }