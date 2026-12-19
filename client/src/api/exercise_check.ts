
import api from "./axios";

export interface CheckedQuestion {
    question_id: number;
    right_answer: string;
    user_right: boolean;
    [key: string]: unknown;
}

export interface ExerciseCheckedResponse {
    data: CheckedQuestion[];
    status: string;
    message: string;
}

export const checkTestAnswers = async (
    exerciseId: number,
    answers: Record<number, string>
): Promise<ExerciseCheckedResponse> => {
    const token = localStorage.getItem("token");

    if (!token) {
        throw new Error("Пользователь не авторизован");
    }

    const response = await api.post<ExerciseCheckedResponse>(
        `/user/courses/exercise/${exerciseId}`,
        { answers },
        {
            headers: {
                Authorization: `bearer ${token}`
            }
        }
    );

    return response.data;
};
