import { useState, type FormEvent } from "react";
import type { TestProps } from "../props/TestProps";
import api from "../../api/axios";
import type { ExerciseCheckedResponse } from "../../api/exercise";

const Test = ({ questions }: TestProps) => {
    const [answers, setAnswers] = useState<Record<number, string>>({});

    const handleSubmit = (e: FormEvent<HTMLFormElement>) => {
        e.preventDefault();

        console.log(answers);

        const checkAnswers = async () => {
            const token = localStorage.getItem("token")
            console.log(token)

            const response = await api.post<ExerciseCheckedResponse>(`/courses/exercise/${questions[0].exercise_id}`, {
                    answers
                }, {
                    headers: {
                        Authorization: `bearer ${token}`
                    },
                });

            console.log(response.data)
        }

        checkAnswers();
    };

    return (
        <div className="
            flex-1 w-full shrink-0
            rounded-3xl
            border border-white/40
            bg-white/20
            backdrop-blur-2xl
            shadow-xl
            p-4 mt-2
        ">
            <h1 className="text-xl font-bold mt-2">
                Test after the lesson
            </h1>

            <form onSubmit={handleSubmit}>

                {questions.map((item) => (
                    <div key={item.question_id} className="mt-2">

                        <p className="text-[14px]">
                            {item.question}
                        </p>

                        {item.variants.map((variant) => (
                            <label
                                key={variant}
                                className="
                                    mb-2 mt-2
                                    flex items-center gap-3
                                    w-full
                                    p-4
                                    rounded-2xl
                                    border border-white/30
                                    bg-white/10
                                    backdrop-blur-xl
                                    cursor-pointer
                                    transition
                                    hover:bg-white/20
                                "
                            >
                                <input
                                    type="radio"
                                    name={`question-${item.question_id}`}
                                    value={variant}
                                    className="accent-[#7F25FB]"
                                    onChange={(e) => {
                                        setAnswers(prev => ({
                                            ...prev,
                                            [item.question_id]: e.target.value
                                        }));
                                    }}
                                />

                                <span>{variant}</span>
                            </label>
                        ))}
                    </div>
                ))}

                <button type="submit" className="w-full
                                    p-4
                                    rounded-2xl
                                    border border-white/30
                                    bg-white/10
                                    backdrop-blur-xl
                                    cursor-pointer
                                    transition
                                    hover:bg-white/20">
                    Submit
                </button>

            </form>
        </div>
    );
};

export default Test;