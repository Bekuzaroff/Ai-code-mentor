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

export { type AIResponse, type AI }