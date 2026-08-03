import MyCourses from "./Mycourses";


function HomePage(){
    function logout(){
        localStorage.removeItem("token");
        localStorage.removeItem("username");
    }
    return <div className="min-h-screen min-w-screen">
        <div className="h-full w-full flex flex-col align-center">

        <nav className="w-full flex flex-row p-4 backdrop-blur-[500px] rounded-b-2xl">
        <a className="logo" href="#">Логотип</a>
            <nav className="flex flex-row justify-end w-full h-full">

                <a href="/home" className="px-4">Последний курс</a>
                <a href="/add_courses" className="px-4">Еще курсы</a>
                <a href="#" className="px-4">Интервью</a>
                <a href="#" className="px-4">Чат</a>
                <a href="/auth" className="px-4" onClick={logout}>Выйти</a>

            </nav>
                
            
        </nav>
            
        </div>

        <MyCourses></MyCourses>
    </div>
}

export default HomePage