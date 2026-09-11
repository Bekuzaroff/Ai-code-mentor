import { useEffect, useState } from "react";
import api from "../../api/axios"
import CourseItem from "../../components/ui/GlassItem";
import type { CourseResponse, Course } from "../../api/course";



function AddCoursesPage(){

    const [items, setItems] = useState<Array<Course> | undefined>([])

    useEffect(() => {
        async function get_courses(){
        try{
            const token = localStorage.getItem("token")

            const courses = await api.get<CourseResponse>("/courses/", {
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

    async function add_course(course_id: number){
        try{
            const token = localStorage.getItem("token")

            await api.post<CourseResponse>("/user/courses/new", 
                {
                    course_id: course_id
                },
                {
                    headers: {
                    Authorization: `bearer ${token}`
                }
                }
                
            );
        }catch(e){
            console.error(e)
        }
        
    }

    const render_items = () => {
        if(items){

            return items.map((item) => {

                return <CourseItem
                key={item.course_id} 
                {...item}
                onClick={() => {
                    add_course(item.course_id)}
                }/>

        }
        )
        }
        return  <div></div>
       
    }

    

    return <div className="w-full h-full px-5 py-2">
        <div>
            <p className="font-black font-bold text-[40px]">
                Add courses
            </p>
        </div>

        <div className="w-[50%] h-full flex flex-row">
            {render_items()}
        </div>
    </div>
}

export default AddCoursesPage