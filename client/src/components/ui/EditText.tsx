import type { EditText_props } from "../props/EditText_props"

function EditText({change, placeholder, inputMode}: EditText_props){
    return <div className="h-[40px] mr-10 ml-10 mt-3 bg-white/20 rounded-xl backdrop-blur-3xl">
        <input type={inputMode} placeholder={placeholder} onChange={(e) => {
            change(e)
        }} className="text-[13px] w-full h-full rounded-xl outline-0 pl-2 border-none hover:border-2 active:border-2 hover:border-[#7F25FB] transition duration-1000" />
    </div>
}

export default EditText