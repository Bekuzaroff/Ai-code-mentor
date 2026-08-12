from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import ForeignKey, Text, String

from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase): # basic declarative class for our database
    pass

db = SQLAlchemy(model_class=Base) # inherits from basic class

# Representations of all our db tables ----->
class Users(db.Model):
    __tablename__ = "users" 
    user_id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(40), nullable=False, unique=True)
    pswrd: Mapped[str] = mapped_column(String(255), nullable=False)
    create_date: Mapped[datetime] = mapped_column()

    def __repr__(self):
        return f"<User {self.username}>"

class Courses(db.Model):
    __tablename__ = "courses" 
    course_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(40), nullable=False)
    desc: Mapped[str] = mapped_column(nullable=False)
    image_path: Mapped[str] = mapped_column(nullable=False)

    def __repr__(self):
        return f"<Course {self.course_id}>"
    
    def to_dict(self):
        return {
            "course_id": self.course_id,
            "name": self.name,
            "desc": self.desc,
            "image_path": self.image_path
        }

class Topics(db.Model):
    __tablename__ = "topics" 
    topic_id: Mapped[int] = mapped_column(primary_key=True)
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.course_id"))
    name: Mapped[str] = mapped_column(String(40), nullable=False)

    def __repr__(self):
        return f"<Topic {self.topic_id}>"

    def to_dict(self):
        return {
            "topic_id": self.topic_id,
            "course_id": self.course_id,
            "name": self.name,
        }

class Lessons(db.Model):
    __tablename__ = "lessons" 
    lesson_id: Mapped[int] = mapped_column(primary_key=True)
    topic_id: Mapped[int] = mapped_column(ForeignKey("topics.topic_id"))
    name: Mapped[str] = mapped_column(String(40), nullable=False)
    desc: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(Text)

    def __repr__(self):
        return f"<Lesson {self.lesson_id}>"

    def to_dict(self):
        return {
            "lesson_id": self.lesson_id,
            "topic_id": self.topic_id,
            "name": self.name,
            "desc": self.desc,
            "content": self.content
        }

class Exercises(db.Model):
    __tablename__ = "exercises" 
    exercise_id: Mapped[int] = mapped_column(primary_key=True)
    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.lesson_id"))
    name: Mapped[str] = mapped_column(nullable=False)

    def __repr__(self):
        return f"<Exercise {self.exercise_id}>"

class UsersCourses(db.Model):
    __tablename__ = "users_courses" 
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.course_id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.user_id"), primary_key=True)
    
    def __repr__(self):
        return f"<Course {self.course_id} of User {self.user_id}>"
    
