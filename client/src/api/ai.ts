import api from "./axios";

interface AIResponse {
    data: AI | undefined;
    status: string;
    message: string;
}

interface AI {
    user_id: string;
    question: string;
    ai_response: string;
}

export async function askAI(question: string) {
    const token = localStorage.getItem("token");
    return api.post<AIResponse>("/ai/ask", {
        question}, {headers: {
            Authorization: `bearer ${token}`,
        }});
}

export { type AIResponse, type AI }