import { create_account, login, type LoginRequest, type SignUpRequest } from "../api/auth";

export async function signIn(data: LoginRequest) {
    const response = await login(data);

    const token = response.data.access_token;

    if (!token) {
        throw new Error("Не удалось получить токен");
    }

    localStorage.setItem("token", token);
    localStorage.setItem("username", data.username);

    return response.data;
}

export async function signUp(data: SignUpRequest) {
    const response = await create_account(data);

    const token = response.data.access_token;

    if (!token) {
        throw new Error("Не удалось получить токен");
    }

    localStorage.setItem("token", token);
    localStorage.setItem("username", data.username);

    return response.data;
}