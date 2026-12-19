import { useEffect, useState } from "react";
import CourseItem from "../../components/ui/CourseItem";
import api from "../../api/axios";
import type { Course } from "../../api/course";
import { useNavigate } from "react-router-dom";
import { fetchUserCourses } from "../../services/course-service";

function Mycourses() {
    const [items, setItems] = useState<Course[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        async function getCourses() {
            try {
                const courses = await fetchUserCourses();
                setItems(courses);
            } catch (e) {
                console.error(e);
            } finally {
                setLoading(false);
            }
        }

        getCourses();
    }, []);

    const nav = useNavigate();

    function navToCurrentCourse(courseId: number) {
        nav("/home/course", {
            state: { course_id: courseId },
        });
    }

    const renderItems = () => {
        return items.map((item) => (
            <CourseItem
                key={item.course_id}
                {...item}
                onClick={() => navToCurrentCourse(item.course_id)}
            />
        ));
    };

    return (
        <div className="min-h-screen bg-zinc-100 p-8">
            <div className="mx-auto max-w-7xl">
                {/* Header */}
                <div className="mb-8">
                    <p className="text-sm font-medium uppercase tracking-wide text-violet-600">
                        Обучение
                    </p>

                    <h1 className="mt-2 text-3xl font-bold tracking-tight text-zinc-950">
                        Мои курсы
                    </h1>

                    <p className="mt-2 text-zinc-500">
                        Продолжайте обучение с того места, где остановились.
                    </p>
                </div>

                {/* Courses */}
                {items && items.length > 0 ? (
                    <div className="grid grid-cols-1 gap-5 md:grid-cols-2 xl:grid-cols-3">
                        {renderItems()}
                    </div>
                ) : (
                    <div className="rounded-3xl border border-zinc-200 bg-white p-12 text-center shadow-sm">
                        <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-violet-100 text-2xl">
                            📚
                        </div>

                        <h2 className="mt-5 text-lg font-semibold text-zinc-900">
                            У вас пока нет курсов
                        </h2>

                        <p className="mt-2 text-sm text-zinc-500">
                            Перейдите в раздел «Еще курсы», чтобы добавить
                            курс.
                        </p>
                    </div>
                )}
            </div>
        </div>
    );
}

export default Mycourses;