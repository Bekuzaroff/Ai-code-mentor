interface Profession{
    profession_id: number;
    name: string;
    desc: string;
    image_path: string;
    onClick: Function
}

interface CourseResponse{
    data: Array<Profession>;
    status: string;
    message: string;
}


interface ProfessionResponse{
    status: string;
    message: string;
}


export { type Profession, type CourseResponse, type ProfessionResponse }