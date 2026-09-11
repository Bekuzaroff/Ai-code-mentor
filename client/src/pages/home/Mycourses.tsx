import { useEffect, useState } from "react";
import CourseItem from "../../components/ui/GlassItem"
import api from "../../api/axios";
import type { CourseResponse, Course } from "../../api/course";
import { useNavigate } from "react-router-dom";

function Mycourses () {
    const [items, setItems] = useState<Array<Course> | undefined>([]);

    useEffect(() => {
        async function get_courses(){
        try{
            const token = localStorage.getItem("token")

            const courses = await api.get<CourseResponse>("/user/courses/", {
                headers: {
                    Authorization: `bearer ${token}`
                }
            })

            setItems(courses.data.data || undefined);
        }catch(e){
            console.error(e)
        }
    }

    get_courses();
    }, []);

    const nav = useNavigate();

    function nav_to_current_course(course_id: number){
        nav("/home/course", {state: {course_id}});
    }

    const render_items = () => {
        if(items){
            return items.map((item) => {
                return <CourseItem key={item.course_id} {...item} onClick={() => {
                    nav_to_current_course(item.course_id);
                }}></CourseItem>
            })
        }
        return <div></div>
    }


    return <div className="w-full h-full px-5 py-2">
        <div>
            <p className="font-black font-bold text-[40px]">
                My courses
            </p>
        </div>

        <div className="w-[50%] h-full flex flex-row">
            {render_items()}
        </div>
    </div>
}

export default Mycourses