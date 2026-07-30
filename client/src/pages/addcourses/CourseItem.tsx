import api from "../../api/axios"
import type { Profession, ProfessionResponse } from "./course";



function CourseItem({ profession_id, name, desc, image_path }: Profession){

    async function add_course(){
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
   

    

    return <button className="course-item-box" onClick={add_course}>
        <img src={`http://localhost:9000/ai-platform/${image_path}`} className="course-logo"/>
        <p className="course-item-title">
            {name}
        </p>
        <p className="course-item-description">
            {desc}
        </p>
    </button>
}

export default CourseItem