

from flask import make_response, request
from transformers import AutoModelForCausalLM, AutoTokenizer

from decorators.protect_route import protect_route



def generate_ai_response(question):
    model_name = "Qwen/Qwen2.5-0.5B-Instruct"  # Specify the model name you want to use

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, device_map="auto", dtype="auto")  # Automatically use GPU if available

    messages = [
    {
        "role": "system",
        "content": "Ты полезный AI-помощник по программированию. если вопрос не по теме, "
        "то скажи что ты создан для программирования. если вопрос по теме, то дай подробный ответ с примерами кода на python."
    },
    {
        "role": "user",
        "content": f"{question}"
    }
    ]

    inputs = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        tokenize=True,
        return_dict=True,
        return_tensors="pt"
    ).to(model.device)

    outputs = model.generate(
        **inputs,
        max_new_tokens=200
    )

    answer = tokenizer.decode(
        outputs[0][inputs["input_ids"].shape[-1]:],
        skip_special_tokens=True
    )

    print(answer)

    # Placeholder for AI response generation logic
    # In a real implementation, this function would call an AI model or service to generate a response based on the question.
    return answer

@protect_route
def ask_ai(user_id):
    try:
        data = request.json
        question = data.get("question")
        ai_response = generate_ai_response(question)

        res_body = {
            "status": "success",
            "message": "AI response generated successfully.",
            "data": {
                "user_id": user_id,
                "question": question,
                "ai_response": ai_response
            }
        }

        return make_response(res_body, 200)
    
    except Exception as e:
        return {"error": str(e)}, 400