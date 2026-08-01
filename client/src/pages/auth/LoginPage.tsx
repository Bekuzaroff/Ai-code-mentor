import type { AxiosError } from "axios";
import { useState, type ChangeEvent, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { login,type ErrorResponse } from "./response";
import EditText from "../../components/ui/EditText";
import GradientBt from "../../components/ui/GradientBt";





function LoginPage(){
  const [username, setUsername] = useState<string>("");
  const [password, setPassword] = useState<string>("");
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

      try {
        const response = await login({
            username,
            pswrd: password
          })

        if (response.data.access_token) {
          localStorage.setItem("token", response.data.access_token);
          localStorage.setItem("username", username);
          navigate("/home", { replace: true });
        } else {
          setError("Не удалось получить токен");
        }
      } catch (err) {
        const error = err as AxiosError<ErrorResponse>;
        console.log(error)
        setError(error.response?.data?.message || "Ошибка логина");
      } finally {
        setLoading(false);
      }
    };






  return <div className="min-w-screen flex flex-row justify-center">
    <div className="w-[350px] min-h-[250px] bg-white/20 rounded-2xl backdrop-blur-md">
      <div className="flex flex-row justify-center mt-2">
        <p className="font-bold font-black text-[20px] mb-2">Login</p>
      </div>
      <EditText inputMode="text" placeholder="Username" change={(e: React.ChangeEvent<HTMLInputElement>) => {
        setUsername(e.target.value)
      }}></EditText>
      <EditText inputMode="password" placeholder="Password" change={(e: React.ChangeEvent<HTMLInputElement>) => {
        setPassword(e.target.value)
      }}></EditText>
      
      {error ? (<div className="flex flex-row justify-center align-middle mt-2 bg-red-400 py-2 mx-[40px] rounded-sm">
        <p className="font-bold text-white text-[8px] mb-2 px-2">{error}</p>
      </div>) : (<div className="flex flex-row justify-center align-middle mt-2 mx-[40px] rounded-sm">
        <p className="font-bold text-white text-[10px] mb-2">{error}</p>
      </div>)}

      <GradientBt bt_text={loading ? "Loading..." : "Login"} click={handleSubmit}></GradientBt>

  </div>
  </div>
}


export default LoginPage