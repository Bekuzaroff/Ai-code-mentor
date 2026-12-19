import { useEffect, useState } from "react";
import api from "../../api/axios";
import CourseItem from "../../components/ui/GlassItem";
import type { CourseResponse, Course } from "../../api/course";

function AddCoursesPage() {
    const [notice, setNotice] = useState("");


    const [items, setItems] = useState<Array<Course> | undefined>([]);

    useEffect(() => {
        async function get_courses() {
            try {
                const token = localStorage.getItem("token");

                const courses = await api.get<CourseResponse>(
                    "/courses/",
                    {
                        headers: {
                            Authorization: `bearer ${token}`,
                        },
                    }
                );

                setItems(courses.data.data || undefined);
            } catch (e) {
                console.error(e);
            }
        }

        get_courses();
    }, []);

    

    async function add_course(course_id: number) {
        try {
            const token = localStorage.getItem("token");

            await api.post<CourseResponse>(
                "/user/courses/new",
                {
                    course_id: course_id,
                },
                {
                    headers: {
                        Authorization: `bearer ${token}`,
                    },
                }
            );
        } catch (e) {
            console.error(e);
        }
    }

    async function get_user_courses() {
            try {
                const token = localStorage.getItem("token");

                const response = await api.get<CourseResponse>(
                    "/user/courses/",
                    {
                        headers: {
                            Authorization: `bearer ${token}`,
                        },
                    }
                );

                

                return response.data.data;
            } catch (e) {
                console.error(e);
            }
        }

    const course_already_added = async (course_id: number) => {
        const user_courses = await get_user_courses();

        if(user_courses == undefined){
            return;
        }

        for (const c of user_courses){
            if (course_id == c.course_id){
                return true;
            }
        }

        return false;
    }

    const render_items = () => {
        if (items) {
            return items.map((item) => {
                return (
                    <CourseItem
                        key={item.course_id}
                        {...item}
                        onClick={async () => {
                            if(await course_already_added(item.course_id)){
                                setNotice("Этот курс уже есть в вашей библиотеке.");
                                return;
                            }
                            add_course(item.course_id);
                        }}
                    />
                );
            });
        }

        return <div></div>;
    };

    return (
        <div className="min-h-screen bg-zinc-100 p-8">
            <div className="mx-auto max-w-7xl">

                {/* Header */}
                <div className="mb-8">
                    <p className="text-sm font-medium uppercase tracking-wide text-violet-600">
                        Каталог
                    </p>

                    <h1 className="mt-2 text-3xl font-bold tracking-tight text-zinc-950">
                        Еще курсы
                    </h1>

                    <p className="mt-2 text-zinc-500">
                        Найдите новый курс и добавьте его в свое обучение.
                    </p>
                </div>

                {/* Courses */}
                {items && items.length > 0 ? (
                    <div className="grid grid-cols-1 gap-5 md:grid-cols-2 xl:grid-cols-3">
                        {render_items()}
                    </div>
                ) : (
                    <div className="rounded-3xl border border-zinc-200 bg-white p-12 text-center shadow-sm">
                        <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-violet-100 text-2xl">
                            📚
                        </div>

                        <h2 className="mt-5 text-lg font-semibold text-zinc-900">
                            Курсов пока нет
                        </h2>

                        <p className="mt-2 text-sm text-zinc-500">
                            Сейчас в каталоге нет доступных курсов.
                        </p>
                    </div>
                )}

                {notice && (
                <div className="mt-5 mb-6 flex items-center justify-between gap-4 rounded-2xl border border-violet-200 bg-violet-50 px-5 py-4">
                    <div className="flex items-center gap-3">
                        <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-violet-100 text-violet-600">
                            <span className="text-lg">ⓘ</span>
                        </div>

                        <div>
                            <p className="text-sm font-semibold text-violet-900">
                                Курс уже добавлен
                            </p>
                            <p className="mt-0.5 text-sm text-violet-700">
                                {notice}
                            </p>
                        </div>
                    </div>

                    <button
                        type="button"
                        onClick={() => setNotice("")}
                        className="rounded-lg px-2 py-1 text-violet-500 transition hover:bg-violet-100 hover:text-violet-800"
                    >
                        ✕
                    </button>
                </div>
            )}
            </div>
        </div>
    );
}

export default AddCoursesPage;