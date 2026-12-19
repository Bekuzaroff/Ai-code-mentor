import { useEffect, useState } from "react";
import user from "./user.png";
import api from "../../api/axios";
import type { UserResponse } from "../../api/user";

const ProfilePage = () => {
    const [username, set_username] = useState<string>('');
    const [date_created, set_date] = useState<string>('');
    
    useEffect(() => {
        const token = localStorage.getItem('token');

        const get_user_detail = async () => {
            const response = await api.get<UserResponse>('/user/detail/',  {
                        headers: {
                            Authorization: `bearer ${token}`,
                        },
                    });
            
            set_username(response.data.data.username);
            set_date(response.data.data.create_date);

        }

        get_user_detail();
    }, [])

    return (
        <div className="min-h-screen bg-zinc-100 p-8">
            <div className="mx-auto max-w-6xl">
                {/* Header */}
                <div className="mb-8">
                    <p className="text-sm font-medium uppercase tracking-wide text-violet-600">
                        Account
                    </p>

                    <h1 className="mt-2 text-3xl font-bold tracking-tight text-zinc-950">
                        Профиль
                    </h1>

                    <p className="mt-2 text-zinc-500">
                        Управление аккаунтом и прогрессом обучения
                    </p>
                </div>

                {/* Profile */}
                <div className="rounded-3xl border border-zinc-200 bg-white p-8 shadow-sm">
                    <div className="flex items-center gap-8">
                        <img
                            src={user}
                            alt="User avatar"
                            className="h-28 w-28 rounded-2xl border border-zinc-200 object-cover"
                        />

                        <div>
                            <h2 className="text-2xl font-bold text-zinc-950">
                                Пользователь
                            </h2>

                            <p className="mt-2 text-zinc-500">
                                mail.com
                            </p>

                            <button className="mt-5 rounded-xl bg-violet-600 px-5 py-2.5 text-sm font-medium text-white transition hover:bg-violet-700">
                                Изменить профиль
                            </button>
                        </div>
                    </div>
                </div>

                {/* Statistics */}
                <div className="mt-6 grid grid-cols-1 gap-5 md:grid-cols-3">
                    <div className="rounded-3xl border border-zinc-200 bg-white p-6 shadow-sm">
                        <p className="text-sm text-zinc-500">
                            Курсов
                        </p>

                        <p className="mt-2 text-3xl font-bold text-zinc-950">
                            0
                        </p>
                    </div>

                    <div className="rounded-3xl border border-zinc-200 bg-white p-6 shadow-sm">
                        <p className="text-sm text-zinc-500">
                            Завершено уроков
                        </p>

                        <p className="mt-2 text-3xl font-bold text-zinc-950">
                            0
                        </p>
                    </div>

                    <div className="rounded-3xl border border-zinc-200 bg-white p-6 shadow-sm">
                        <p className="text-sm text-zinc-500">
                            Решено заданий
                        </p>

                        <p className="mt-2 text-3xl font-bold text-zinc-950">
                            0
                        </p>
                    </div>
                </div>

                {/* Account */}
                <div className="mt-6 rounded-3xl border border-zinc-200 bg-white p-8 shadow-sm">
                    <h2 className="text-xl font-bold text-zinc-950">
                        Аккаунт
                    </h2>

                    <div className="mt-6 space-y-5">
                        <div>
                            <p className="text-sm text-zinc-500">
                                Email
                            </p>

                            <p className="mt-1 font-medium text-zinc-900">
                                в разработке
                            </p>
                        </div>

                        <div>
                            <p className="text-sm text-zinc-500">
                                Имя пользователя
                            </p>

                            <p className="mt-1 font-medium text-zinc-900">
                                {username}
                            </p>
                        </div>

                        <div>
                            <p className="text-sm text-zinc-500">
                                Дата регистрации
                            </p>

                            <p className="mt-1 font-medium text-zinc-900">
                                {new Date(date_created).toLocaleString("ru-RU")}
                            </p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default ProfilePage;