import type { EditText_props } from "../props/EditText_props";

function EditText({
    change,
    placeholder,
    inputMode,
}: EditText_props) {
    return (
        <div className="mx-10 mt-3 h-10">
            <input
                type={inputMode}
                placeholder={placeholder}
                onChange={(e) => {
                    change(e);
                }}
                className="h-full w-full rounded-xl border border-zinc-200 bg-zinc-50 px-3 text-[13px] text-zinc-900 outline-none transition placeholder:text-zinc-400 hover:border-zinc-300 focus:border-violet-500 focus:bg-white focus:ring-2 focus:ring-violet-100"
            />
        </div>
    );
}

export default EditText;