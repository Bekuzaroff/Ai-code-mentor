import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";


import "./styles/global.css";
import "./styles/auth.css";
import './styles/home.css'
import './styles/courses.css'
import AuthPage from "./pages/auth/AuthPage";
import HomePage from "./pages/home/HomePage";
import type { JSX } from "react/jsx-runtime";
import AddCoursesPage from "./pages/addcourses/AddCoursesPage";

const ProtectedRoute = ({ children }: { children: JSX.Element }) => {
  const token = localStorage.getItem("token");
  return token ? children : <Navigate to="/auth" replace />;
};

function App() {
  return <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/auth" replace />} />
        <Route path="/auth" element={<AuthPage></AuthPage>} />
        <Route path="/home/add_courses" element={<AddCoursesPage></AddCoursesPage>} />
        <Route
          path="/home"
          element={
            <ProtectedRoute>
              <HomePage />
            </ProtectedRoute>
          }
        />
      </Routes>
    </BrowserRouter>
}

export default App;