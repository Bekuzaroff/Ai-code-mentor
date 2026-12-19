
import { useState, type FormEvent } from "react";

import type { TestProps } from "../props/TestProps";

import api from "../../api/axios";

import type { ExerciseCheckedResponse } from "../../api/exercise_check";

const Test = ({ questions }: TestProps) => {
    const [attempt, setAttempt] = useState(0);
    const [answers, setAnswers] = useState<Record<number, string>>({});
    const [checkedResult, setCheckedResult] =
        useState<ExerciseCheckedResponse | null>(null);

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
        e.preventDefault();

        if (loading || checkedResult) return;

        try {
            setLoading(true);
            setError("");

            const token = localStorage.getItem("token");

            const response = await api.post<ExerciseCheckedResponse>(
                `/user/courses/exercise/${questions[0].exercise_id}`,
                { answers },
                {
                    headers: {
                        Authorization: `bearer ${token}`,
                    },
                }
            );

            setCheckedResult(response.data);
        } catch (error) {
            console.error("Ошибка проверки ответов:", error);
            setError("Не удалось проверить ответы. Попробуйте ещё раз.");
        } finally {
            setLoading(false);
        }
    };

    const resetTest = () => {
        setAnswers({});
        setCheckedResult(null);
        setError("");
        setAttempt(prev => prev + 1);
    };

    const score =
        checkedResult?.data.filter((item) => item.user_right).length ?? 0;

    const total = questions.length;

    return (
        <div key={attempt} className="w-full rounded-3xl border border-zinc-200 bg-white p-6 shadow-sm">
            <div className="mb-6">
                <p className="text-sm font-medium uppercase tracking-wide text-violet-600">
                    Тест
                </p>

                <h2 className="mt-2 text-xl font-bold tracking-tight text-zinc-950">
                    Проверь свои знания
                </h2>

                <p className="mt-1 text-sm text-zinc-500">
                    Выберите один вариант ответа для каждого вопроса.
                </p>
            </div>

            {checkedResult && (
                <div className="mb-6 rounded-2xl border border-violet-200 bg-violet-50 p-5">
                    <p className="text-sm font-medium text-violet-700">
                        Результат тестирования
                    </p>

                    <p className="mt-1 text-2xl font-bold text-zinc-950">
                        {score} из {total}
                    </p>

                    <p className="mt-1 text-sm text-zinc-600">
                        {score === total
                            ? "Отличная работа! Все ответы правильные."
                            : "Тест завершён. Посмотрите, какие ответы нужно исправить."}
                    </p>
                </div>
            )}

            <form onSubmit={handleSubmit}>
                <div className="space-y-8">
                    {questions.map((item, index) => {
                        const result = checkedResult?.data.find(
                            (r) => r.question_id === item.question_id
                        );

                        return (
                            <div
                                key={item.question_id}
                                className="border-b border-zinc-100 pb-7 last:border-0 last:pb-0"
                            >
                                <div className="flex gap-3">
                                    <div className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-violet-100 text-xs font-bold text-violet-700">
                                        {index + 1}
                                    </div>

                                    <p className="pt-1 text-sm font-semibold leading-6 text-zinc-900">
                                        {item.question}
                                    </p>
                                </div>

                                <div className="mt-4 space-y-2 pl-10">
                                    {item.variants.map((variant) => {
                                        const isSelected =
                                            answers[item.question_id] === variant;

                                        const isCorrectAnswer =
                                            result?.right_answer === variant;

                                        let variantStyle =
                                            "border-zinc-200 bg-zinc-50 hover:border-violet-200 hover:bg-violet-50";

                                        if (checkedResult) {
                                            if (isCorrectAnswer) {
                                                variantStyle =
                                                    "border-green-300 bg-green-50 text-green-800";
                                            } else if (isSelected) {
                                                variantStyle =
                                                    "border-red-300 bg-red-50 text-red-800";
                                            } else {
                                                variantStyle =
                                                    "border-zinc-200 bg-zinc-50 opacity-60";
                                            }
                                        }

                                        return (
                                            <label
                                                key={variant}
                                                className={`flex w-full items-center gap-3 rounded-xl border px-4 py-3 text-sm transition ${variantStyle} ${
                                                    checkedResult
                                                        ? "cursor-default"
                                                        : "cursor-pointer"
                                                }`}
                                            >
                                                <input
                                                    type="radio"
                                                    name={`question-${item.question_id}`}
                                                    value={variant}
                                                    checked={isSelected}
                                                    disabled={!!checkedResult}
                                                    className="h-4 w-4 accent-violet-600"
                                                    onChange={(e) => {
                                                        setAnswers((prev) => ({
                                                            ...prev,
                                                            [item.question_id]:
                                                                e.target.value,
                                                        }));
                                                    }}
                                                />

                                                <span>{variant}</span>

                                                {checkedResult &&
                                                    isCorrectAnswer && (
                                                        <span className="ml-auto font-semibold text-green-700">
                                                            Правильно
                                                        </span>
                                                    )}

                                                {checkedResult &&
                                                    isSelected &&
                                                    !result?.user_right && (
                                                        <span className="ml-auto font-semibold text-red-600">
                                                            Неверно
                                                        </span>
                                                    )}
                                            </label>
                                        );
                                    })}
                                </div>
                            </div>
                        );
                    })}
                </div>

                {error && (
                    <p className="mt-5 text-sm text-red-600">{error}</p>
                )}

                {!checkedResult ? (
                    <button
                        type="submit"
                        disabled={loading || questions.length === 0}
                        className="mt-8 w-full rounded-xl bg-violet-600 px-4 py-3 text-sm font-semibold text-white transition hover:bg-violet-700 disabled:cursor-not-allowed disabled:opacity-50"
                    >
                        {loading ? "Проверяем..." : "Проверить ответы"}
                    </button>
                ) : (
                    <button
                        type="button"
                        onClick={resetTest}
                        className="mt-8 w-full rounded-xl bg-violet-600 px-4 py-3 text-sm font-semibold text-white transition hover:bg-violet-700"
                    >
                        Пройти заново
                    </button>
                )}
            </form>
        </div>
    );
};

export default Test;
