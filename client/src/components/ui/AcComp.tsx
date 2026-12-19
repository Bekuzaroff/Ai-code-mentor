import { useState } from "react";

import type { AcCompProps } from "../props/AcCompProps";

function AcComp({
    topic,
    selectedLesson,
    onLessonClick,
}: AcCompProps) {
    const [isOpen, setIsOpen] = useState(false);

    return (
        <div className="w-full">
            <button
                type="button"
                onClick={() => setIsOpen(!isOpen)}
                className={`flex w-full items-center justify-between rounded-xl px-3 py-3 text-left text-sm font-medium transition ${
                    isOpen
                        ? "bg-zinc-100 text-zinc-950"
                        : "text-zinc-600 hover:bg-zinc-50 hover:text-zinc-950"
                }`}
            >
                <span>{topic.name}</span>

                <span
                    className={`text-xs text-zinc-400 transition-transform duration-200 ${
                        isOpen ? "rotate-180" : ""
                    }`}
                >
                    ▼
                </span>
            </button>

            {isOpen && (
                <div className="ml-3 mt-1 border-l border-zinc-200 pl-2">
                    {topic.lessons.map((lesson) => (
                        <button
                            key={lesson.lesson_id}
                            type="button"
                            onClick={() => onLessonClick(lesson)}
                            className={`w-full rounded-lg px-3 py-2 text-left text-sm transition ${
                                selectedLesson?.lesson_id ===
                                lesson.lesson_id
                                    ? "bg-violet-600 font-medium text-white"
                                    : "text-zinc-500 hover:bg-zinc-50 hover:text-zinc-950"
                            }`}
                        >
                            {lesson.name}
                        </button>
                    ))}
                </div>
            )}
        </div>
    );
}

export default AcComp;