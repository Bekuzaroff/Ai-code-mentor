import api from "../../api/axios"
import type { Profession, ProfessionResponse } from "../../pages/addcourses/course";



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
   

    

    return <div className="w-[300px] h-[300px] flex flex-row justify-center backdrop-blur-[30px] m-4 rounded-2xl border-white border-2">
        <button className="w-full h-full flex flex-col justify-center" onClick={add_course}>
        <div className="w-full flex flex-row justify-center">
            <img src={`http://localhost:9000/ai-platform/${image_path}`} className="w-[100px] h-[100px] m-1"/>
        </div>
        <div className="w-full flex flex-col justify-center items-center mt-5">
            <p className="course-item-title">
            {name}
        </p>
        <p className="course-item-description">
            {desc}
        </p>
        </div>
    </button>
    </div>
}

export default CourseItem