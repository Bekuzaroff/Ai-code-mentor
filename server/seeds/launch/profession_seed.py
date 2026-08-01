from db.db import Exercise, Lesson, db, Profession, Topic
from cloud.storage_service import StorageService

storage_service = StorageService() # initialize storage service

def seed_profession(prof_name):
    with open(prof_name["image_path"], "rb") as file:
        path = storage_service.upload_file(file, prof_name["image_name"])

    profession = Profession(
            name=prof_name["name"],
            desc=prof_name["desc"],
            image_path=path
        )
    
    db.session.add(profession)
    db.session.commit()

    for topic_data in prof_name["topics"]:
        topic = Topic(
            prof_id=profession.profession_id,
            name=topic_data["name"]
        )
        db.session.add(topic)
        db.session.commit()

        for lesson_data in topic_data["lessons"]:
            lesson = Lesson(
                topic_id=topic.topic_id,
                name=lesson_data["name"]
            )
            db.session.add(lesson)
            db.session.commit()

            for exercise_data in lesson_data["exercises"]:
                exercise = Exercise(
                    lesson_id=lesson.lesson_id,
                    name=exercise_data["name"]
                )
                db.session.add(exercise)
                db.session.commit()

    print(f"added seed to db completle with {prof_name["name"]}")


    