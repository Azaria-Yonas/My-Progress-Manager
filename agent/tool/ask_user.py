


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
            }
        },
        "required": ["question"],
        "additionalProperties": False
    },
    "strict": True
}


def ask_user(question: str, wb, queue):

    wb.send(question)

    user_response = queue.listen()

    return user_response



