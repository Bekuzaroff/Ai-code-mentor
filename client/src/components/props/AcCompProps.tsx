import type { Lesson, Topic } from "../../api/topic";

interface AcCompProps {
    topic: Topic;
    selectedLesson: Lesson | null;
    onLessonClick: (lesson: Lesson) => void;
}

export { type AcCompProps }