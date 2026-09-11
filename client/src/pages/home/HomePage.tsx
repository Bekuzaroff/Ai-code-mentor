import { useState } from "react";
import MyCourses from "./Mycourses";
import AddCoursesPage from "../addcourses/AddCoursesPage";
import ProfilePage from "../profile/ProfilePage";


function HomePage(){
    function logout(){
        localStorage.removeItem("token");
        localStorage.removeItem("username");
    }

    const [page, setPage] = useState<number>(0);

    const render_page = (page_n: number) => {
        switch(page_n){
                case 0:
                    return <MyCourses></MyCourses>
                case 1:
                    return <AddCoursesPage></AddCoursesPage>
                case 2:
                    return <div></div>
                case 3:
                    return <div></div>
                case 4:
                    return <ProfilePage></ProfilePage>
                default:
                    return <div></div>
            }
    }
    

    return <div className="min-h-screen min-w-screen">
        <div className="h-full w-full flex flex-col align-center">

        <nav className="m-4 w-[calc(100%-2rem)] flex flex-row p-4 shrink-0

                    rounded-3xl
                    border
                    border-white/40

                    bg-white/20
                    backdrop-blur-2xl

                    shadow-xl">
        <a className="logo" href="#">Логотип</a>
            <nav className="flex flex-row justify-end w-full h-full">

                <a href="#" className="px-4" onClick={() => {
                    setPage(0);
                }}>Мои курсы</a>
                <a href="#" className="px-4" onClick={() => {
                    setPage(1);
                }}>Еще курсы</a>
                <a href="#" className="px-4" onClick={() => {
                    setPage(2);
                }}>Интервью</a>
                <a href="#" className="px-4" onClick={() => {
                    setPage(3);
                }}>Чат</a>
                <a href="#" className="px-4" onClick={() => {
                    setPage(4);
                }}>Профиль</a>
                <a href="/auth" className="px-4" onClick={logout}>Выйти</a>

            </nav>
                
            
        </nav>
            
        </div>

        {render_page(page)} {/* our current page by number */}
        
    </div>
}

export default HomePage