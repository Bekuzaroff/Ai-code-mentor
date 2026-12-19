import os
from flask import Flask
from flask_cors import CORS
from db.db import db
from api_methods.auth.auth import greet, signin_user, signup_user
from api_methods.courses.courses import add_new_course_user, check_test_answers, get_all_courses, get_course_detail_by_id, get_courses_user, get_exercise_by_lesson, get_users_courses_count # database instance and tables
from configuration.config import Config
from seeds.launch.profession_seed import seed_profession
from api_methods.ai.ai import ask_ai
from api_methods.user.user import get_user_details
from decorators.protect_route import protect_route
from seeds.profs.backend_python_seed import BACKEND

def create_app():
    app = Flask(__name__) # app enter-point

    # ------ Настройка CORS
    CORS(app, 
         origins=["http://127.0.0.1:5173", "http://127.0.0.1:3000", "http://localhost:5173"],  # разрешённые фронты
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # разрешённые методы
         allow_headers=["Content-Type", "Authorization"],  # разрешённые заголовки
         supports_credentials=True  # поддержка кук/токенов
    )

    # ------ DB URL WITH CONFIG WILE WITH ENV VARS
    DB_URL = f"postgresql://{Config.user}:{Config.password}@{Config.host}:{Config.port}/{Config.db_name}" # database fully concatanated URL

    # db settings (db_URL, Secretkey, etc.)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['SQLALCHEMY_DATABASE_URI'] = DB_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    return app

app = create_app() # our main object of backend

# AUTH ROUTES ----
@app.post("/auth/user/new/") # all the API routes |
def create_user():
    return signup_user()

@app.post("/auth/user/") # all the API routes |
def sign_in():
    return signin_user()

@app.get("/")
def greeting():
    return greet()
# -----------------

# PROTECTED ROUTES ---
@app.get("/courses/")
def get_courses():
    return get_all_courses()

@app.get("/user/courses/<id>")
def get_course_detail(id):
    return get_course_detail_by_id(id)

@app.get("/user/courses/lesson/<id>")
def get_practice_by_lesson(id):
    return get_exercise_by_lesson(id)

@app.post("/user/courses/exercise/<exercise_id>")
@protect_route
def check_exercise(user_id, exercise_id):
    return check_test_answers(user_id, exercise_id)

@app.post("/user/courses/new")
def add_new_course():
    return add_new_course_user()

@app.get("/user/courses/")
def get_user_courses():
    return get_courses_user()

@app.get("/user/courses/count")
def get_courses_count():
    return get_users_courses_count()
# -------------------
# AI ROUTES ---
@app.post("/ai/ask")
def ask_ai_route():
    return ask_ai()
# -------------------
# -------------------
# --- User data
@app.get("/user/detail/")
def user_detail():
    return get_user_details()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        seed_profession(BACKEND)
    app.run(debug=True)


# all the stuff to do
# 2. Clean CSS and comment the code
# 3. handle all the exception in python
# 4. make navigation to current course
# 5. move all the API logic to isolated file (not in component)

# figure out with code
# create exercises component
# profile screen
    

    
    


    

