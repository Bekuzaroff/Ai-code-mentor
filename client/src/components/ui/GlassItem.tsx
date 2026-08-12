import type { CourseItemProps } from "../../api/course";

function CourseItem({
    name,
    desc,
    image_path,
    onClick
}: CourseItemProps) {

    return (
        <div className="
            w-full
            max-w-[320px]
            h-[340px]

            rounded-3xl
            border border-white/40
            bg-white/20
            backdrop-blur-2xl
            shadow-xl
            m-2
            overflow-hidden
            transition-all duration-300
            hover:-translate-y-1
            hover:bg-white/30
        ">

            <button
                className="
                    w-full
                    h-full
                    flex
                    flex-col
                    items-center
                    text-left
                    p-5
                "
                onClick={onClick}
            >

                <div className="
                    w-full
                    h-[160px]
                    flex
                    items-center
                    justify-center
                    rounded-2xl
                    bg-white/10
                ">
                    <img
                        src={`http://localhost:9000/ai-platform/${image_path}`}
                        alt={name}
                        className="w-24 h-24 object-contain"
                    />
                </div>

                <div className="w-full mt-5">
                    <p className="text-xl font-bold">
                        {name}
                    </p>

                    <p className="
                        mt-2
                        text-sm
                        text-gray-600
                        line-clamp-3
                    ">
                        {desc}
                    </p>
                </div>

                <div className="
                    mt-auto
                    w-full
                    text-sm
                    font-semibold
                    text-[#7F25FB]
                ">
                    Открыть курс →
                </div>

            </button>
        </div>
    );
}

export default CourseItem;