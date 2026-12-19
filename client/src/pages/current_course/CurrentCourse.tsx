import { useEffect, useState, type FormEvent } from "react";

import { useLocation } from "react-router-dom";

import api from "../../api/axios";

import type { Lesson, Topic, TopicResponse } from "../../api/topic";

import AcComp from "../../components/ui/AcComp";

import type { Exercise, ExerciseResponse } from "../../api/exercise";

import Test from "../../components/ui/Test";

import type { AIResponse } from "../../api/ai";

const CurrentCourse = () => {
    const location = useLocation();

    const { course_id } = location.state || {};

    const [topics, setTopics] = useState<Topic[]>([]);

    const [selectedLesson, setSelectedLesson] =
        useState<Lesson | null>(null);

    const [exercise, setExercise] =
        useState<Exercise | null>(null);

    const [messages, setMessages] = useState([
        {
            role: "assistant",
            text: "Привет! Я помогу тебе разобраться с этим курсом.",
        },
    ]);

    const [message, setMessage] = useState("");

    const submit_question = (e: FormEvent<HTMLFormElement>) => {
        e.preventDefault();

        if (!message.trim()) return;

        setMessages((prev) => [
            ...prev,
            { role: "user", text: message },
        ]);

        setMessage("");

        const ask_ai = async () => {
            try {
                const access_token =
                    localStorage.getItem("token");

                const result = await api.post<AIResponse>(
                    `/ai/ask`,
                    {
                        question: message,
                    },
                    {
                        headers: {
                            Authorization: `bearer ${access_token}`,
                        },
                    }
                );

                if (result.data.data) {
                    setMessages((prev) => [
                        ...prev,
                        {
                            role: "assistant",
                            text:
                                "" +
                                result.data.data?.ai_response,
                        },
                    ]);

                    setMessage("");
                }
            } catch (error) {
                console.error(error);
            }
        };

        ask_ai();
    };

    useEffect(() => {
        if (!course_id) return;

        const getTopics = async () => {
            try {
                const access_token =
                    localStorage.getItem("token");

                const result = await api.get<TopicResponse>(
                    `/user/courses/${course_id}`,
                    {
                        headers: {
                            Authorization: `bearer ${access_token}`,
                        },
                    }
                );

                setTopics(result.data.data);
            } catch (error) {
                console.error(error);
            }
        };

        getTopics();
    }, [course_id]);

    useEffect(() => {
        const getExercise = async () => {
            try {
                const access_token =
                    localStorage.getItem("token");

                const result =
                    await api.get<ExerciseResponse>(
                        `/user/courses/lesson/${selectedLesson?.lesson_id}`,
                        {
                            headers: {
                                Authorization: `bearer ${access_token}`,
                            },
                        }
                    );

                setExercise(result.data.data);
            } catch (error) {
                console.error(error);
            }
        };

        getExercise();
    }, [selectedLesson]);

    return (
        <div className="min-h-screen bg-zinc-100 p-6">
            <div className="flex min-h-[calc(100vh-3rem)] gap-6">

                {/* LEFT SIDEBAR */}
                <aside className="flex w-[320px] shrink-0 flex-col overflow-hidden rounded-3xl border border-zinc-200 bg-white shadow-sm">

                    {/* Course header */}
                    <div className="border-b border-zinc-200 p-5">
                        <p className="text-xs font-semibold uppercase tracking-wider text-violet-600">
                            Курс
                        </p>

                        <h2 className="mt-1 text-xl font-bold text-zinc-950">
                            Содержание
                        </h2>
                    </div>

                    {/* Topics */}
                    <div className="flex-1 overflow-y-auto p-4">
                        <div className="space-y-2">
                            {topics.map((topic) => (
                                <AcComp
                                    key={topic.topic_id}
                                    topic={topic}
                                    selectedLesson={selectedLesson}
                                    onLessonClick={
                                        setSelectedLesson
                                    }
                                />
                            ))}
                        </div>
                    </div>

                    {/* AI */}
                    <div className="border-t border-zinc-200 p-4">
                        <div className="mb-3 flex items-center gap-3">
                            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-violet-600 text-sm font-bold text-white">
                                AI
                            </div>

                            <div>
                                <h2 className="text-sm font-semibold text-zinc-950">
                                    AI-помощник
                                </h2>

                                <p className="text-xs text-zinc-400">
                                    Помощь по курсу
                                </p>
                            </div>
                        </div>

                        <div className="flex h-[300px] flex-col overflow-hidden rounded-2xl border border-zinc-200 bg-zinc-50">

                            {/* Messages */}
                            <div className="flex-1 space-y-3 overflow-y-auto p-3">
                                {messages.map(
                                    (item, index) => (
                                        <div
                                            key={index}
                                            className={`flex ${
                                                item.role ===
                                                "user"
                                                    ? "justify-end"
                                                    : "justify-start"
                                            }`}
                                        >
                                            <div
                                                className={`max-w-[85%] rounded-2xl px-3 py-2 text-sm leading-5 ${
                                                    item.role ===
                                                    "user"
                                                        ? "bg-violet-600 text-white"
                                                        : "bg-white text-zinc-700 border border-zinc-200"
                                                }`}
                                            >
                                                {item.text}
                                            </div>
                                        </div>
                                    )
                                )}
                            </div>

                            {/* Input */}
                            <form
                                className="flex gap-2 border-t border-zinc-200 bg-white p-2"
                                onSubmit={submit_question}
                            >
                                <input
                                    value={message}
                                    onChange={(e) =>
                                        setMessage(
                                            e.target.value
                                        )
                                    }
                                    placeholder="Задайте вопрос..."
                                    className="min-w-0 flex-1 rounded-xl border border-zinc-200 bg-zinc-50 px-3 py-2 text-sm text-zinc-900 outline-none transition placeholder:text-zinc-400 focus:border-violet-500 focus:ring-2 focus:ring-violet-100"
                                />

                                <button
                                    type="submit"
                                    className="rounded-xl bg-violet-600 px-4 text-white transition hover:bg-violet-700"
                                >
                                    →
                                </button>
                            </form>
                        </div>
                    </div>
                </aside>

                {/* RIGHT SIDE */}
                <main className="flex min-w-0 flex-1 flex-col gap-6">

                    {/* Lesson */}
                    <section className="min-h-[500px] flex-1 rounded-3xl border border-zinc-200 bg-white p-8 shadow-sm">

                        {selectedLesson ? (
                            <div className="mx-auto max-w-4xl">

                                <p className="text-sm font-medium uppercase tracking-wide text-violet-600">
                                    Урок
                                </p>

                                <h1 className="mt-2 text-3xl font-bold tracking-tight text-zinc-950">
                                    {selectedLesson.name}
                                </h1>

                                <p className="mt-3 text-zinc-500">
                                    {selectedLesson.desc}
                                </p>

                                <div className="my-8 h-px bg-zinc-200" />

                                <div className="whitespace-pre-wrap leading-8 text-zinc-700">
                                    {`${selectedLesson.content}`}
                                </div>
                            </div>
                        ) : (
                            <div className="flex h-full min-h-[400px] items-center justify-center">
                                <div className="text-center">

                                    <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-violet-100 text-2xl">
                                        📖
                                    </div>

                                    <h2 className="mt-5 text-xl font-semibold text-zinc-950">
                                        Выберите урок
                                    </h2>

                                    <p className="mt-2 text-sm text-zinc-500">
                                        Выберите урок в меню слева,
                                        чтобы начать обучение.
                                    </p>

                                </div>
                            </div>
                        )}
                    </section>

                    {/* Exercises */}
                    <section className="rounded-3xl border border-zinc-200 bg-white p-8 shadow-sm">

                        <div className="mb-6">
                            <p className="text-sm font-medium uppercase tracking-wide text-violet-600">
                                Практика
                            </p>

                            <h2 className="mt-2 text-2xl font-bold text-zinc-950">
                                Проверь себя
                            </h2>

                            <p className="mt-2 text-sm text-zinc-500">
                                Закрепи материал, выполнив задания
                                по текущему уроку.
                            </p>
                        </div>

                        {exercise ? (
                            <Test
                                questions={exercise?.questions}
                            />
                        ) : (
                            <div className="rounded-2xl border border-dashed border-zinc-300 bg-zinc-50 p-8 text-center">
                                <p className="text-sm text-zinc-400">
                                    Выберите урок, чтобы увидеть
                                    задания.
                                </p>
                            </div>
                        )}
                    </section>
                </main>
            </div>
        </div>
    );
};

export default CurrentCourse;