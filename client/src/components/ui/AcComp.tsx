import { useState } from "react";
import type { Topic, Lesson } from "../../api/topic";
import type { AcCompProps } from "../props/AcCompProps";





function AcComp({
    topic,
    selectedLesson,
    onLessonClick
}: AcCompProps) {

    const [isOpen, setIsOpen] = useState(false);


    return (
        <div className="w-full">

            <button
                type="button"
                onClick={() => setIsOpen(!isOpen)}
                className="
                    w-full
                    flex
                    items-center
                    justify-between
                    px-4
                    py-3
                    rounded-xl

                    text-left
                    font-medium

                    hover:bg-white/20
                    transition
                "
            >

                <span>
                    {topic.name}
                </span>

                <span
                    className={`
                        transition-transform
                        ${isOpen ? "rotate-180" : ""}
                    `}
                >
                    ▼
                </span>

            </button>


            {/* Lessons */}

            {isOpen && (

                <div className="ml-3 mt-1">

                    {topic.lessons.map((lesson) => (

                        <button
                            key={lesson.lesson_id}
                            type="button"
                            onClick={() => onLessonClick(lesson)}
                            className={`
                                w-full
                                text-left
                                px-3
                                py-2
                                rounded-lg
                                text-sm
                                transition

                                ${
                                    selectedLesson?.lesson_id === lesson.lesson_id
                                        ? "bg-[#CB3CFF]/30 text-[#6d16a0]"
                                        : "hover:bg-white/20"
                                }
                            `}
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