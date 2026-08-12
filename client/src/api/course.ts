interface Course{
    course_id: number;
    name: string;
    desc: string;
    image_path: string;
}

interface CourseItemProps extends Course{
    onClick: (() => void);
}

interface CourseResponse{
    data: Array<Course> | undefined;
    status: string;
    message: string;
}





export { type Course, type CourseResponse, type CourseItemProps}