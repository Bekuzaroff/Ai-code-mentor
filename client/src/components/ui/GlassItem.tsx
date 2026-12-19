import type { CourseItemProps } from "../../api/course";

function CourseItem({
    name,
    desc,
    image_path,
    onClick,
}: CourseItemProps) {
    return (
        <div className="group w-full overflow-hidden rounded-3xl border border-zinc-200 bg-white shadow-sm transition-all duration-200 hover:-translate-y-1 hover:shadow-lg">
            <button
                type="button"
                className="flex h-[340px] w-full flex-col p-5 text-left"
                onClick={onClick}
            >
                <div className="flex h-[160px] w-full items-center justify-center overflow-hidden rounded-2xl bg-zinc-100">
                    <img
                        src={`http://localhost:9000/ai-platform/${image_path}`}
                        alt={name}
                        className="h-24 w-24 object-contain transition-transform duration-200 group-hover:scale-105"
                    />
                </div>

                <div className="mt-5 w-full">
                    <p className="text-xl font-bold tracking-tight text-zinc-950">
                        {name}
                    </p>

                    <p className="mt-2 line-clamp-3 text-sm leading-6 text-zinc-500">
                        {desc}
                    </p>
                </div>

                <div className="mt-auto flex w-full items-center justify-between pt-4 text-sm font-semibold text-violet-600">
                    <span>Открыть курс</span>

                    <span className="transition-transform duration-200 group-hover:translate-x-1">
                        →
                    </span>
                </div>
            </button>
        </div>
    );
}

export default CourseItem;