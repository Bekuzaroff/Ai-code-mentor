interface ExerciseResponse{
    data: Exercise,
    status: string,
    message: string
}

interface ExerciseChecked extends Exercise {
    user_right: boolean
}

interface Exercise{
    exercise_id: number,
    questions: Question[],
    tasks: Task[]
}

interface Question{
    question_id: number
    exercise_id: number
    question: string
    right_answer: string
    variants: string[]
}

interface Task{
    task_id: number
    exercise_id: number
    task: string
}


import api from "./axios";

export interface CheckedQuestion {
    question_id: number;
    right_answer: string;
    user_right: boolean;
    [key: string]: unknown;
}

interface ExerciseCheckedResponse {
    data: CheckedQuestion[];
    status: string;
    message: string;
}

export async function checkTestAnswers(
    exerciseId: number,
    answers: Record<number, string>
): Promise<ExerciseCheckedResponse> {
    const token = localStorage.getItem("token");

    if (!token) {
        throw new Error("Пользователь не авторизован");
    }

    const response = await api.post<ExerciseCheckedResponse>(
        `/user/courses/exercise/${exerciseId}`,
        { answers },
        {
            headers: {
                Authorization: `bearer ${token}`,
            },
        }
    );

    return response.data;
}


export { type Task, type Question, type Exercise, type ExerciseResponse, type ExerciseChecked, type ExerciseCheckedResponse }