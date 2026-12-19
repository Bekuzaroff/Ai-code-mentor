import {
    getCourses,
    getUserCourses,
    addCourse,
    getCourseTopics,
    getLessonExercise,
} from "../api/course";

async function fetchUserCourses() {
    const response = await getUserCourses();

    return response.data.data ?? [];
}

export async function fetchAllCourses() {
    const response = await getCourses();
    return response.data.data ?? [];
}

export async function fetchUserCourseIds() {
    const response = await getUserCourses();

    return new Set(
        (response.data.data ?? []).map(
            course => course.course_id
        )
    );
}

export async function addCourseToUser(courseId: number) {
    await addCourse(courseId);
}

export async function fetchCourseTopics(courseId: number) {
    const response = await getCourseTopics(courseId);
    return response.data.data;
}

export async function fetchLessonExercise(lessonId: number) {
    const response = await getLessonExercise(lessonId);
    return response.data.data;
}


export { fetchUserCourses };