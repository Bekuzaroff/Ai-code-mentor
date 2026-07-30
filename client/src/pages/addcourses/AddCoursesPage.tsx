import { useEffect, useState } from "react";
import api from "../../api/axios"
import CourseItem from "./CourseItem";
import type { CourseResponse, Profession } from "./course";



function AddCoursesPage(){

    const [items, setItems] = useState<Array<Profession>>([])

    useEffect(() => {
        async function get_courses(){
        const token = localStorage.getItem("token")

        const courses = await api.get<CourseResponse>("/courses/", {
            headers: {
                Authorization: `bearer ${token}`
            }
        })

        setItems(courses.data.data);
         console.log(courses.data.data)
    }

    get_courses();
    }, []);

    

    return <div className="add-courses-page">
        {items.map((item) => {
            return <CourseItem key={item.profession_id} 
            profession_id={item.profession_id} name={item.name} 
            desc={item.desc} image_path={item.image_path}/>
        }
        )}
    </div>
}

export default AddCoursesPage