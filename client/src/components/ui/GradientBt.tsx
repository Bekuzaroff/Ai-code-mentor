import type { GradientBt_props } from "../props/GradientBt_props"

function GradientBt({bt_text, click}: GradientBt_props){
    return <div className="opacity-40 hover:opacity-100 transition-normal duration-1000 backdrop-blur-[2px] h-[40px] mr-10 ml-10 mt-3  bg-gradient-to-r from-[#CB3CFF] to-[#7F25FB] rounded-xl">
        <button onClick={() => {
            click()
        }} className="w-full h-full text-white cursor-pointer font-bold text-[10px] hover:text-[15px] transition-normal duration-1000">{bt_text}</button>
    </div>
}

export default GradientBt