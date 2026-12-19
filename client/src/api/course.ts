import api from "./axios";
import type { ExerciseResponse } from "./exercise";
import type { TopicResponse } from "./topic";

interface Course{
    course_id: number;
    name: string;
    desc: string;
    image_path: string;
}

interface CourseItemProps extends Course{
    onClick: (() => void);
}

interface CourseResponse{
    data: Array<Course> | undefined;
    status: string;
    message: string;
}

async function getCourses() {
    const token = localStorage.getItem("token")
    return api.get<CourseResponse>("/courses/", {
                        headers: {
                            Authorization: `bearer ${token}`,
                        },
    });
}

async function addCourse(courseId: number) {
    const token = localStorage.getItem("token")
    return api.post("/user/courses/new", {
        course_id: courseId}, {headers: {
                            Authorization: `bearer ${token}`,
                        }});
}

async function getUserCourses() {
    const token = localStorage.getItem("token")
    return api.get<CourseResponse>("/user/courses/", {
                        headers: {
                            Authorization: `bearer ${token}`,
                        },
                    });
}

export async function getCourseTopics(courseId: number) {
    const token = localStorage.getItem("token")
    return api.get<TopicResponse>(`/user/courses/${courseId}`, {
                        headers: {
                            Authorization: `bearer ${token}`,
                        },
                    });
}

export async function getLessonExercise(lessonId: number) {
    const token = localStorage.getItem("token")
    return api.get<ExerciseResponse>(
        `/user/courses/lesson/${lessonId}`, {
                        headers: {
                            Authorization: `bearer ${token}`,
                        },
        }
    );
}



export { getUserCourses, getCourses, addCourse };


export { type Course, type CourseResponse, type CourseItemProps}