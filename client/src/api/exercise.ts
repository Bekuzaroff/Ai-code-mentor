interface ExerciseResponse{
    data: Exercise,
    status: string,
    message: string
}

interface ExerciseCheckedResponse{
    data: ExerciseChecked[],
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

export { type Task, type Question, type Exercise, type ExerciseResponse, type ExerciseChecked, type ExerciseCheckedResponse }