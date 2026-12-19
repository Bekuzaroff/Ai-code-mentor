import { useState } from "react";

import MyCourses from "./Mycourses";
import AddCoursesPage from "../addcourses/AddCoursesPage";
import ProfilePage from "../profile/ProfilePage";
import { useNavigate } from "react-router-dom";

function HomePage() {
    const navigate = useNavigate();

    function logout() {

        navigate("/auth", { replace: true });

        localStorage.removeItem("token");
        localStorage.removeItem("username");
    }

    const [page, setPage] = useState<number>(0);

    const render_page = (page_n: number) => {
        switch (page_n) {
            case 0:
                return <MyCourses />;

            case 1:
                return <AddCoursesPage />;

            case 2:
                return <div></div>;

            case 3:
                return <div></div>;

            case 4:
                return <ProfilePage />;

            default:
                return <div></div>;
        }
    };

    const navItemClass = (active: boolean) => {
        return `w-full rounded-xl px-4 py-3 text-left text-sm font-medium transition ${
            active
                ? "bg-violet-600 text-white"
                : "text-zinc-400 hover:bg-zinc-800 hover:text-white"
        }`;
    };

    return (
        <div className="min-h-screen bg-zinc-100">
            <aside className="fixed left-0 top-0 flex h-screen w-64 flex-col bg-zinc-950 p-5 text-white">
                {/* Logo */}
                <div className="mb-10 px-2">
                    <div className="text-xl font-bold tracking-tight">
                        Code<span className="text-violet-500">Lab</span>
                    </div>

                    <p className="mt-1 text-xs text-zinc-500">
                        Learning platform
                    </p>
                </div>

                {/* Navigation */}
                <nav className="flex flex-col gap-2">
                    <button
                        type="button"
                        className={navItemClass(page === 0)}
                        onClick={() => {
                            setPage(0);
                        }}
                    >
                        Мои курсы
                    </button>

                    <button
                        type="button"
                        className={navItemClass(page === 1)}
                        onClick={() => {
                            setPage(1);
                        }}
                    >
                        Еще курсы
                    </button>

                    {/*
                    <button
                        type="button"
                        className={navItemClass(page === 2)}
                        onClick={() => {
                            setPage(2);
                        }}
                    >
                        Интервью
                    </button>

                    <button
                        type="button"
                        className={navItemClass(page === 3)}
                        onClick={() => {
                            setPage(3);
                        }}
                    >
                        Чат
                    </button>
                    */}

                    <button
                        type="button"
                        className={navItemClass(page === 4)}
                        onClick={() => {
                            setPage(4);
                        }}
                    >
                        Профиль
                    </button>
                </nav>

                {/* Logout */}
                <div className="mt-auto">
                    <button
                        type="button"
                        onClick={logout}
                        className="w-full rounded-xl px-4 py-3 text-left text-sm font-medium text-zinc-400 transition hover:bg-zinc-800 hover:text-white"
                    >
                        Выйти
                    </button>
                </div>
            </aside>

            {/* Main content */}
            <main className="ml-64 min-h-screen bg-zinc-100">
                {render_page(page)}
            </main>
        </div>
    );
}

export default HomePage;