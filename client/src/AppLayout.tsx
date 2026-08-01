import { type ReactNode } from "react";


interface Props {
    children: ReactNode;
}


export default function AppLayout({children}: Props){

    return (
        <div className="
            min-w-screen
            relative
            min-h-screen
            overflow-hidden
            bg-[#FAFAFC]
        ">

            {/* background blobs */}

            <div
                className="
                absolute
                -top-52
                -left-52
                h-[900px]
                w-[900px]
                rounded-full
                bg-[#CB3CFF]/30
                blur-[40px]
                "
            />


            <div
                className="
                absolute
                -bottom-60
                -right-52
                h-[900px]
                w-[900px]
                rounded-full
                bg-[#7F25FB]/30
                blur-[40px]
                "
            />


            <div
                className="
                relative
                z-10
                min-h-screen
                min-w-screen
                flex
                items-center
                justify-center
                "
            >

                {children}

            </div>


        </div>
    )
}