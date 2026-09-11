
import os

from flask import make_response, request
import jwt

from db.db import Courses, Exercises, Lessons, Questions, Tasks, Topics, Users, UsersCourses, db
from api_methods.auth.errors import JWTException


def protect_route():
    '''
    needed to protect routes from unauthorized users
        return: 
            user_id: int
    '''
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

    return user_id

def get_all_courses():
    try:
        user_id = protect_route() # check if user is authorized to get courses

        Users.query.filter_by(user_id=user_id).one_or_404(f"no user with id {user_id}") # returns 404 if user does not exist
        
        courses = Courses.query.all() # getting professions from db

        response_body = { 
            "data": [p.to_dict() for p in courses], # convert profs to dict (custom class can't be converted to json)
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
        user_id = protect_route() # check if user is authorized to get courses
        
        users_new_course = UsersCourses(
            course_id=request.json["course_id"],
            user_id=user_id
        )
        
        
        db.session.add(users_new_course) # adding profession to user account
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
        user_id = protect_route() # check if user is authorized to get courses
        
        users_courses = UsersCourses.query.filter_by(user_id=user_id).all() # getting profession_ids which user has 
        course_ids = [user_course.course_id for user_course in users_courses] # make list from only that ids (we only need them)

        courses = db.session.query(Courses).filter(Courses.course_id.in_(course_ids)) # getting professions from Professions table 
        # with ids user has

        response_body = {
            "data": [course.to_dict() for course in courses],
            "status": "success",
            "message": "get successfully"
        }

        return make_response(response_body, 200)

    except BaseException as e:

        error_response = {"error": str(e)}
        status_code = 400
        e = str(e)

        return make_response(error_response, status_code)

def get_course_detail_by_id(id):

    protect_route()

    topics = Topics.query.filter_by(course_id=id).all()
    data = []
    
    for topic in topics:
        lessons = Lessons.query.filter_by(topic_id=topic.topic_id)

        topic = topic.to_dict()
        topic["lessons"] = [lesson.to_dict() for lesson in lessons]

        data.append(topic)

    response_body = {
        "data": data,
        "status": "success",
        "message": "lessons successfully"
    }

    response = make_response(response_body, 200)

    response.headers.add('Access-Control-Allow-Origin', '*') # for backwards compatibility

    return response

def get_exercise_by_lesson(id):

    protect_route()

    exercise = Exercises.query.filter_by(lesson_id=id).one_or_404() 

    questions = Questions.query.filter_by(exercise_id=exercise.exercise_id).all()
    tasks = Tasks.query.filter_by(exercise_id=exercise.exercise_id).all()
    
    data = {
        "exercise_id": exercise.exercise_id,
        "questions": [q.to_dict() for q in questions],
        "tasks": [t.to_dict() for t in tasks]
    }
    
    res_body = {
        "data": data,
        "status": "success",
        "message": "get exercises part successfully"
    }

    response = make_response(res_body, 200)

    response.headers.add('Access-Control-Allow-Origin', '*') # for backwards compatibility

    return response

def check_test_answers(exercise_id):

    protect_route()

    questions = Questions.query.filter_by(exercise_id=exercise_id).all()

    user_answers = request.json["answers"]

    right_user = []

    for i in range(len(questions)):
        questions[i] = questions[i].to_dict()
        if str(questions[i]["question_id"]) in user_answers:
            if questions[i]["right_answer"] == user_answers[str(questions[i]["question_id"])]:
                questions[i]["user_right"] = True
                
            else:
                questions[i]["user_right"] = False
        else:
            questions[i]["user_right"] = False

        right_user.append(questions[i])

    res_body = {
        "data": right_user,
        "status": "success",
        "message": "exercise checked successfully"
    }

    response = make_response(res_body, 200)

    response.headers.add('Access-Control-Allow-Origin', '*') # for backwards compatibility

    return response







