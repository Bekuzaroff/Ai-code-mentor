import { useEffect, useState } from "react";
import CourseItem from "../../components/ui/GlassItem"
import api from "../../api/axios";
import type { CourseResponse, Profession } from "../addcourses/course";

function Mycourses () {
    const [items, setItems] = useState<Array<Profession>>([]);

    useEffect(() => {
        async function get_courses(){
        const token = localStorage.getItem("token")

        const courses = await api.get<CourseResponse>("/user/courses/", {
            headers: {
                Authorization: `bearer ${token}`
            }
        })

        setItems(courses.data.data);
         console.log(courses.data.data)
    }

    get_courses();
    }, []);

    function nav_to_current_course(){
        return "";
    }




    return <div className="w-full h-full px-5 py-2">
        <div>
            <p className="font-black font-bold text-[40px]">
                My courses
            </p>
        </div>

        <div className="w-full h-full grid grid-cols-2">
            {items.map((item) => {
                return <CourseItem profession_id={item.profession_id} name={item.name} desc={item.desc} image_path={item.image_path} onClick={() => {
                    nav_to_current_course();
                }}></CourseItem>
            })}
        </div>
    </div>
}

export default Mycourses