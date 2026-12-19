import { useState } from "react";
import SignUpPage from "./SignupPage";
import LoginPage from "./LoginPage";

function AuthPage() {
    const [has_account, setHasAccount] = useState<boolean>(false);

    return (
        <div className="min-h-screen w-full bg-zinc-100 flex">

            {/* Left side */}
            <div className="hidden lg:flex lg:w-1/2 bg-zinc-950 text-white relative overflow-hidden">
                <div className="absolute w-[500px] h-[500px] rounded-full bg-violet-600/20 blur-3xl -top-40 -left-40" />
                <div className="absolute w-[400px] h-[400px] rounded-full bg-violet-500/10 blur-3xl bottom-[-150px] right-[-100px]" />

                <div className="relative z-10 flex flex-col justify-between w-full p-12 xl:p-16">

                    <div>
                        <div className="flex items-center gap-3">
                            <div className="w-10 h-10 rounded-2xl bg-violet-600 flex items-center justify-center">
                                <span className="text-lg font-black">AI</span>
                            </div>

                            <span className="text-lg font-bold tracking-tight">
                                Code<span className="text-violet-500">Lab</span>
                            </span>
                        </div>
                    </div>

                    <div className="max-w-lg">
                        <p className="text-sm uppercase tracking-[0.3em] text-zinc-500 mb-5">
                            Learn. Practice. Build.
                        </p>

                        <h1 className="text-5xl xl:text-6xl font-bold leading-[1.05] tracking-tight">
                            Become better
                            <span className="text-violet-500"> every day.</span>
                        </h1>

                        <p className="mt-6 text-zinc-400 text-lg leading-relaxed max-w-md">
                            Учись, решай задачи, проходи собеседования
                            и отслеживай свой прогресс в одном месте.
                        </p>
                    </div>

                    <div className="text-sm text-zinc-600">
                        © 2026 Learning Platform
                    </div>
                </div>
            </div>

            {/* Right side */}
            <div className="w-full lg:w-1/2 min-h-screen flex items-center justify-center p-6 sm:p-10">
                <div className="w-full max-w-[420px]">

                    <div className="mb-10">
                        <p className="text-sm font-medium text-violet-600 mb-2">
                            {has_account ? "WELCOME BACK" : "GET STARTED"}
                        </p>

                        <h2 className="text-3xl sm:text-4xl font-bold text-zinc-950 tracking-tight">
                            {has_account ? "С возвращением" : "Создать аккаунт"}
                        </h2>

                        <p className="mt-3 text-zinc-500">
                            {has_account
                                ? "Войди в свой аккаунт и продолжи обучение."
                                : "Создай аккаунт, чтобы начать обучение."
                            }
                        </p>
                    </div>

                    <div className="bg-white border border-zinc-200 rounded-3xl p-7 sm:p-8 shadow-[0_20px_60px_rgba(0,0,0,0.06)]">
                        {has_account ? <LoginPage /> : <SignUpPage />}
                    </div>

                    <div className="flex justify-center mt-6">
                        <button
                            type="button"
                            onClick={() => setHasAccount(!has_account)}
                            className="text-sm text-zinc-500 hover:text-zinc-950 transition"
                        >
                            {has_account
                                ? "Нет аккаунта? "
                                : "Уже есть аккаунт? "
                            }

                            <span className="font-semibold text-violet-600">
                                {has_account ? "Зарегистрироваться" : "Войти"}
                            </span>
                        </button>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default AuthPage;