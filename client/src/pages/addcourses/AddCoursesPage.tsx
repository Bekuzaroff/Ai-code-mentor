import { useEffect, useState } from "react";
import api from "../../api/axios"
import CourseItem from "../../components/ui/GlassItem";
import type { CourseResponse, Profession, ProfessionResponse } from "./course";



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

    async function add_course(profession_id: number){
        const token = localStorage.getItem("token")

        const courses = await api.post<ProfessionResponse>("/user/courses/new", 
            {
                profession_id: profession_id
            },
            {
                headers: {
                Authorization: `bearer ${token}`
            }
            }
            
        );

        console.log(courses.data)
        
    }

    

    return <div className="min-h-screen min-w-screen flex flex-row justify-center">
        {items.map((item) => {
            return <CourseItem key={item.profession_id} 
            profession_id={item.profession_id} name={item.name} 
            desc={item.desc} image_path={item.image_path} onClick={() => {
                add_course(item.profession_id)
            }}/>
        }
        )}
    </div>
}

export default AddCoursesPage