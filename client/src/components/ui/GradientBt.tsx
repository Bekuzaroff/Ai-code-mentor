import type { GradientBt_props } from "../props/GradientBt_props";

function GradientBt({ bt_text, click }: GradientBt_props) {
    return (
        <div className="mx-10 h-10">
            <button
                type="button"
                onClick={() => {
                    click();
                }}
                className="h-full w-full rounded-xl bg-violet-600 px-4 text-xs font-semibold text-white transition duration-200 hover:bg-violet-700 hover:shadow-md hover:shadow-violet-200"
            >
                {bt_text}
            </button>
        </div>
    );
}

export default GradientBt;