import { useState, type ChangeEvent, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import api from "../../api/axios";
import type { AxiosError } from "axios";
import type { AuthResponse, ErrorResponse } from "./response";
import EditText from "../../components/ui/EditText";
import GradientBt from "../../components/ui/GradientBt";





function SignUpPage(){
    const [username, setUsername] = useState<string>("");
    const [password, setPassword] = useState<string>("");
    const [confirmPassword, setConfirmPassword] = useState<string>("");
    const [error, setError] = useState<string>("");
    const [loading, setLoading] = useState<boolean>(false);
    const navigate = useNavigate();

    const handleSubmit = async () => {
      setError("");
      setLoading(true);

      if (username.length < 3) {
        setError("Имя пользователя должно быть минимум 3 символа");
        setLoading(false);
        return;
      }

      if (password.length < 6) {
        setError("Пароль должен быть минимум 6 символов");
        setLoading(false);
        return;
      }

      if (password !== confirmPassword) {
        setError("Пароли не совпадают");
        setLoading(false);
        return;
      }

      try {
        const response = await api.post<AuthResponse>(
          `auth/user/new/`,
          {
            username,
            pswrd: password
          }
        );

        if (response.data.access_token) {
          localStorage.setItem("token", response.data.access_token);
          localStorage.setItem("username", username);
          navigate("/home", { replace: true });
        } else {
          setError("Не удалось получить токен");
        }
      } catch (err) {
        const error = err as AxiosError<ErrorResponse>;
        console.log(error.message)
        setError(error.response?.data?.message || "Ошибка регистрации");
      } finally {
        setLoading(false);
      }
    };
  
    return <div className="min-w-screen flex flex-row justify-center">
    <div className="w-[350px] min-h-[300px] bg-white/20 rounded-2xl backdrop-blur-md">
      
      <div className="flex flex-row justify-center mt-2">
        <p className="font-bold font-black text-[20px] mb-2">Sign Up</p>
      </div>

      <EditText placeholder="Username" change={(e: React.ChangeEvent<HTMLInputElement, HTMLInputElement>) => {
        setUsername(e.target.value)
        setError("")
      }}></EditText>
      <EditText inputMode="password" placeholder="Password" change={(e: React.ChangeEvent<HTMLInputElement, HTMLInputElement>) => {
        setPassword(e.target.value)
        setError("")
      }}></EditText>
      <EditText inputMode="password" placeholder="Confirm Password" change={(e: React.ChangeEvent<HTMLInputElement, HTMLInputElement>) => {
        setConfirmPassword(e.target.value)
        setError("")
      }}></EditText>

      {error ? (<div className="flex flex-row justify-center align-middle mt-2 bg-red-400 py-2 mx-[40px] rounded-sm">
        <p className="font-bold text-white text-[8px] mb-2 px-2">{error}</p>
      </div>) : (<div className="flex flex-row justify-center align-middle mt-2 mx-[40px] rounded-sm">
        <p className="font-bold text-white text-[10px] mb-2">{error}</p>
      </div>)}

      <GradientBt bt_text={loading ? "Loading..." : "Sign Up"} click={handleSubmit}></GradientBt>
  
  </div>
  </div>
}

export default SignUpPage