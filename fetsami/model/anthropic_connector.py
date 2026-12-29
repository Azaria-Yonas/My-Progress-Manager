from anthropic import Anthropic



class AnthropicModel:
    """I will primarily be using the anthropic model for tasks requiring lots of resoning .""" 

    def __init__(self, KEY, model = "claude-opus-5", max_output_tokens = 500, reasoning = None):
        self.client = Anthropic(api_key=KEY)
        self.model = model
        self.reasoning = reasoning
        self.output = max_output_tokens


    def test_connection(self, questions):

        response = self.client.messages.create (
            model=self.model,
            max_tokens=self.output,
            system="Answer the question minimally.",
            messages=[{"role": "user", "content": questions}]
        )

        text = ""
        for item in response.content:
            if item.type == "text":
                text += item.text

        print(text)
        return text


    def request(self, message, parsed = None):

        response = self.client.messages.create (
            model=self.model,
            max_tokens=self.output,
            system=str(message["instructions"]),
            messages=[{"role": "user", "content": message["input"]}],
            output_config={"effort": self.reasoning}
        )

        if parsed:
            return self.parse_response(response)

        return response


    def parse_response(self, response):

        parsed = {
            "id": response.id,
            "status": response.stop_reason,
            "error": None,
            "text": "",
            "refusal": None,
            "function_calls": []
        }

        if response.stop_reason == "max_tokens":
            parsed["error"] = "max_tokens"

        for item in response.content:
            if item.type == "text":
                parsed["text"] += item.text

            elif item.type == "tool_use" and response.stop_reason != "max_tokens":
                parsed["function_calls"].append({
                    "call_id": item.id,
                    "name": item.name,
                    "arguments": item.input
                })

        if response.stop_reason == "refusal":
            parsed["refusal"] = parsed["text"] or "refusal"

        return parsed



if __name__ == "__main__":
    KEY = "2222"

    test_model = AnthropicModel(KEY)

    test_model.test_connection("Can you write me haiku about Ai agents?")





