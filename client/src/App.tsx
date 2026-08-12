import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";


import "./global.css";

import AuthPage from "./pages/auth/AuthPage";
import HomePage from "./pages/home/HomePage";
import type { JSX } from "react/jsx-runtime";
import AddCoursesPage from "./pages/addcourses/AddCoursesPage";
import AppLayout from "./AppLayout";
import CurrentCourse from "./pages/current_course/CurrentCourse";

const ProtectedRoute = ({ children }: { children: JSX.Element }) => {
  const token = localStorage.getItem("token");
  return token ? children : <Navigate to="/auth" replace />;
};

function App() { 
  return (
    <BrowserRouter>

      <AppLayout>

        <Routes>

          <Route 
            path="/" 
            element={<Navigate to="/auth" replace />} 
          />

          <Route 
            path="/auth" 
            element={<AuthPage />} 
          />

          <Route
            path="/home"
            element={
              <ProtectedRoute>
                <HomePage />
              </ProtectedRoute>
            }
          />

          <Route 
            path="/home/course" 
            element={<CurrentCourse></CurrentCourse>} 
          />

        </Routes>

      </AppLayout>

    </BrowserRouter>
  )
}

export default App;