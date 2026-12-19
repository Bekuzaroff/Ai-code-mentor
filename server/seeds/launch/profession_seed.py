from db.db import Exercises, Lessons, Questions, Tasks, db, Courses, Topics
from cloud.storage_service import StorageService

storage_service = StorageService() # initialize storage service

def seed_profession(prof_name):
    # with open(prof_name["image_path"], "rb") as file:
    #     path = storage_service.upload_file(file, prof_name["image_name"]) # <- uncomment when you want images in cloud

    course = Courses(
            name=prof_name["name"],
            desc=prof_name["desc"],
            image_path="path"
        )
    
    db.session.add(course)
    db.session.commit()

    for topic_data in prof_name["topics"]:
        topic = Topics(
            course_id=course.course_id,
            name=topic_data["name"]
        )
        db.session.add(topic)
        db.session.commit()

        for lesson_data in topic_data["lessons"]:
            lesson = Lessons(
                topic_id=topic.topic_id,
                name=lesson_data["name"],
                desc=lesson_data["desc"],
                content=lesson_data["content"]
            )
            db.session.add(lesson)
            db.session.commit()

            exercise = Exercises(lesson_id=lesson.lesson_id)

            db.session.add(exercise)
            db.session.commit()

            for question_data in lesson_data["exercise"]["questions"]:
                question = Questions(
                    exercise_id=exercise.exercise_id,
                    question=question_data["question"],
                    right_answer = question_data["right_answer"],
                    variants=question_data["variants"]
                )

                db.session.add(question)
                db.session.commit()

            for task_data in lesson_data["exercise"]["tasks"]:
                task = Tasks(
                    exercise_id=exercise.exercise_id,
                    task=task_data["task"],
                )   
                db.session.add(task)
                db.session.commit()
            

    print(f"added seed to db completle with {prof_name["name"]}")


    