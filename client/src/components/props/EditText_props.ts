interface EditText_props{
    change: Function
    placeholder?: string
    inputMode?: "text" | "email" | "numeric" | "decimal" | "tel" | "search" | "url" | "password" | "none" | "text" | undefined
}

export { type EditText_props}