

REPLY = {
    "type": "function",
    "name": "reply",
    "description": "Reply to the user in response to there query. Should be final.",
    "parameters": {
        "type": "object",
        "properties": {
            "reply": {
                "type": "string",
                "description": "The reply to be sent to the user."
            }
        },
        "required": ["question"],
        "additionalProperties": False
    },
    "strict": True
}


def reply(message, ws):
    """
    Message: Message to sent to the user in response -> str
    ws: Function (web socket in most cases) to forward the message
    """
    if not isinstance(message, str):
        message = str(message)
    ws(message)
    



