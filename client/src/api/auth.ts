import api from "./axios";

interface AuthResponse {
  access_token: string;
  status: string;
  message: string;
}

interface LoginRequest {
  username: string,
  pswrd: string
}

interface SignUpRequest {
  username: string,
  pswrd: string
}

interface ErrorResponse {
  status?: string;
  message?: string;
}


async function login(body: LoginRequest){
    return api.post<AuthResponse>(
          `auth/user/`,
          body
        );
}

async function create_account(body: SignUpRequest) {
  return await api.post<AuthResponse>(
                "auth/user/new/",
                body
            );
}

export type { AuthResponse, LoginRequest, SignUpRequest, ErrorResponse};
export { login, create_account};


