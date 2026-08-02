import { useState } from "react"
import SignUpPage from "./SignupPage";
import LoginPage from "./LoginPage";

function AuthPage(){

    const [has_account, setHasAccount] = useState<boolean>(false)

    return (<div className="min-w-screen min-h-screen flex flex-col justify-center">
        <div className="min-w-screen flex flex-row justify-center">
    <div className="w-[350px] min-h-[310px] rounded-2xl backdrop-blur-[80px] border-2 border-white">
      
      {has_account ? (<LoginPage></LoginPage>) : (<SignUpPage></SignUpPage>)}

      
  
  </div>
  </div>
        

        <span className=" text-[10px] mt-2 min-w-screen flex flex-row justify-center text-black" style={{ cursor: "pointer" }} onClick={() => {
            setHasAccount(!has_account)
        }}> {has_account ? ("нет аккаунта?") : ("уже есть аккаунт?")} </span>
    </div>);
}

export default AuthPage