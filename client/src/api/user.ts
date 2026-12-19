interface UserResponse {
    data: User;
    status: string;
    message: string;
}


interface User {
    username: string,
    create_date: string
}

export {type UserResponse, type User}