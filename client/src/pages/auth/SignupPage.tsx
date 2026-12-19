import { useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import type { AxiosError } from "axios";
import type { ErrorResponse } from "../../api/auth";
import { signUp } from "../../services/auth-service";

function SignUpPage() {
    const [username, setUsername] = useState<string>("");
    const [password, setPassword] = useState<string>("");
    const [confirmPassword, setConfirmPassword] = useState<string>("");
    const [error, setError] = useState<string>("");
    const [loading, setLoading] = useState<boolean>(false);

    const navigate = useNavigate();

    const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
        e.preventDefault();
    
        setError("");
    
        if (username.length < 3) {
            setError("Имя пользователя должно быть минимум 3 символа");
            return;
        }
    
        if (password.length < 6) {
            setError("Пароль должен быть минимум 6 символов");
            return;
        }
    
        try {
            setLoading(true);
    
            await signUp({
                username,
                pswrd: password,
            });
    
            navigate("/home", { replace: true });
    
        } catch (err) {
            const error = err as AxiosError<ErrorResponse>;
    
            setError(
                error.response?.data?.message ||
                (err instanceof Error ? err.message : "Ошибка входа")
            );
        } finally {
            setLoading(false);
        }
    };

    return (
        <form
            onSubmit={handleSubmit}
            className="flex flex-col"
        >

            <div className="mb-6">
                <h3 className="text-2xl font-bold text-zinc-950">
                    Регистрация
                </h3>

                <p className="text-sm text-zinc-500 mt-1">
                    Это займёт всего несколько минут
                </p>
            </div>

            <div className="flex flex-col gap-2 mb-4">
                <label className="text-sm font-medium text-zinc-700">
                    Username
                </label>

                <input
                    type="text"
                    value={username}
                    autoComplete="username"
                    placeholder="Придумайте username"
                    onChange={(e) => {
                        setUsername(e.target.value);
                        setError("");
                    }}
                    className="
                        w-full
                        h-12
                        px-4
                        rounded-xl
                        border border-zinc-200
                        bg-zinc-50
                        text-zinc-950
                        outline-none
                        transition
                        placeholder:text-zinc-400
                        focus:bg-white
                        focus:border-violet-500
                        focus:ring-4
                        focus:ring-violet-500/10
                    "
                />
            </div>

            <div className="flex flex-col gap-2 mb-4">
                <label className="text-sm font-medium text-zinc-700">
                    Password
                </label>

                <input
                    type="password"
                    value={password}
                    autoComplete="new-password"
                    placeholder="Придумайте пароль"
                    onChange={(e) => {
                        setPassword(e.target.value);
                        setError("");
                    }}
                    className="
                        w-full
                        h-12
                        px-4
                        rounded-xl
                        border border-zinc-200
                        bg-zinc-50
                        text-zinc-950
                        outline-none
                        transition
                        placeholder:text-zinc-400
                        focus:bg-white
                        focus:border-violet-500
                        focus:ring-4
                        focus:ring-violet-500/10
                    "
                />
            </div>

            <div className="flex flex-col gap-2 mb-5">
                <label className="text-sm font-medium text-zinc-700">
                    Confirm password
                </label>

                <input
                    type="password"
                    value={confirmPassword}
                    autoComplete="new-password"
                    placeholder="Повторите пароль"
                    onChange={(e) => {
                        setConfirmPassword(e.target.value);
                        setError("");
                    }}
                    className="
                        w-full
                        h-12
                        px-4
                        rounded-xl
                        border border-zinc-200
                        bg-zinc-50
                        text-zinc-950
                        outline-none
                        transition
                        placeholder:text-zinc-400
                        focus:bg-white
                        focus:border-violet-500
                        focus:ring-4
                        focus:ring-violet-500/10
                    "
                />
            </div>

            {error && (
                <div className="mb-5 rounded-xl border border-red-200 bg-red-50 px-4 py-3">
                    <p className="text-sm font-medium text-red-600">
                        {error}
                    </p>
                </div>
            )}

            <button
                type="submit"
                disabled={loading}
                className="
                    h-12
                    rounded-xl
                    bg-violet-600
                    text-white
                    font-semibold
                    transition
                    hover:bg-violet-700
                    active:scale-[0.99]
                    disabled:opacity-50
                    disabled:cursor-not-allowed
                "
            >
                {loading ? "Создание..." : "Создать аккаунт"}
            </button>

        </form>
    );
}

export default SignUpPage;