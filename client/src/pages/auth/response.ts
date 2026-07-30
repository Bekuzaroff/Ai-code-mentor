import api from "../../api/axios";

interface AuthResponse {
  access_token: string;
  status: string;
  message: string;
}

interface ErrorResponse {
  status?: string;
  message?: string;
}

async function login(data: { username: string; pswrd: string }){
    return api.post<AuthResponse>(
          `auth/user/`,
          data
        );
}

export type { AuthResponse, ErrorResponse};
export { login };


