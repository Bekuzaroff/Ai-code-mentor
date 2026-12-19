import { askAI } from "../api/ai";

export async function sendQuestionToAI(question: string) {
    const response = await askAI(question);
    return response.data.data;
}