interface TopicResponse {
    data: Topic[];
    status: string;
    message: string;
}


interface Topic {
    topic_id: number;
    course_id: number;
    name: string;
    lessons: Lesson[];
}


interface Lesson {
    lesson_id: number;
    topic_id: number;
    name: string;
    desc: string;
    content: string;
}


export {
    type Topic,
    type Lesson,
    type TopicResponse
};