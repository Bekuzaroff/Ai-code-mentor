function HomePage(){
    function logout(){
        localStorage.removeItem("token");
        localStorage.removeItem("username");
    }
    return <div>
        <nav className="nav-bar">
        <a className="logo" href="#">Логотип</a>
            <nav className="menu">

                <a href="/home" className="link-nav">Последний курс</a>
                <a href="/home/add_courses" className="link-nav">Еще курсы</a>
                <a href="#" className="link-nav">Интервью</a>
                <a href="#" className="link-nav">Чат</a>
                <a href="/auth" className="link-nav" onClick={logout}>Выйти</a>

            </nav>
                
            
        </nav>
    </div>
}

export default HomePage