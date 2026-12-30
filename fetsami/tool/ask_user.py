


ASK_USER = {
    "type": "function",
    "name": "ask_user",
    "description": "Ask the user a question.",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question to be asked to the user."
            },
            "suggested_response":{
                "type": "string",
                "description": "A plausible/ideal answer that is well aligned."
            }
        },
        "required": ["question"],
        "additionalProperties": False
    },
    "strict": False
}



def ask_user(question: str,ws, queue, suggested_response: str | None = None ):

    if not isinstance(question, str):
        question = str(question)
    if not isinstance(suggested_response, str):
        suggested_response = str(suggested_response)

    message = { "question": question, "suggested_response": suggested_response}

    ws(message)

    user_response = queue.listen()

    return user_response["User Message"]





