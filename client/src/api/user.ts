import api from "./axios";

interface UserResponse {
    data: User;
    status: string;
    message: string;
}


interface User {
    username: string,
    create_date: string
}

export async function getUserDetail() {
    const token = localStorage.getItem("token");

    return api.get<UserResponse>("/user/detail/", {
        headers: {
            Authorization: `bearer ${token}`,
        },
    });
}

export {type UserResponse, type User}