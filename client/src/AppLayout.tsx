import { type ReactNode } from "react";

interface Props {
    children: ReactNode;
}

export default function AppLayout({ children }: Props) {
    return (
        <div className="min-h-screen min-w-full bg-zinc-100">
            <div className="relative z-10 min-h-screen min-w-full">
                {children}
            </div>
        </div>
    );
}